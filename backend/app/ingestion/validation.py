"""Content-based MIME detection, extension allowlist, and upload safety guards (SEC22, SEC37)."""

from __future__ import annotations

import zipfile
from dataclasses import dataclass
from pathlib import Path

from app.ingestion.models import IngestionError, IngestionErrorCode

ALLOWED_EXTENSIONS: dict[str, str] = {
    ".pdf": "application/pdf",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".md": "text/markdown",
    ".txt": "text/plain",
}

_REQUIRED_DOCX_ENTRIES: frozenset[str] = frozenset({"[Content_Types].xml", "word/document.xml"})


@dataclass(frozen=True)
class ValidatedFile:
    """Result of validating an uploaded or corpus file by content."""

    path: Path
    extension: str
    mime_type: str
    size_bytes: int


def validate_filename_safe(filename: str) -> str:
    """Reject path traversal, NUL bytes, or empty filenames."""
    if not filename or "\x00" in filename:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message="Tên tệp không hợp lệ.",
            status_code=415,
        )
    if "/" in filename or "\\" in filename or ".." in Path(filename).parts:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message="Tên tệp chứa ký tự đường dẫn không hợp lệ.",
            status_code=415,
        )
    return filename


def validate_upload_metadata(
    *,
    filename: str,
    size_bytes: int,
    max_upload_bytes: int = 20_971_520,
) -> str:
    """Validate upload filename extension and byte size before queuing ingestion."""
    safe_name = validate_filename_safe(filename)
    ext = Path(safe_name).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message=f"Định dạng tệp '{ext or 'unknown'}' không được hỗ trợ.",
            status_code=415,
        )
    if size_bytes <= 0:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message="Tệp rỗng không có nội dung.",
            status_code=422,
        )
    if size_bytes > max_upload_bytes:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UPLOAD_TOO_LARGE,
            message="Tệp vượt quá dung lượng tải lên tối đa.",
            status_code=413,
        )
    return ALLOWED_EXTENSIONS[ext]


def _validate_pdf_bytes(path: Path) -> None:
    with path.open("rb") as fh:
        header = fh.read(16)
    if not header.startswith(b"%PDF-"):
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message="Tệp không có chữ ký PDF hợp lệ (%PDF-).",
            status_code=415,
        )


def _validate_docx_zip(
    path: Path,
    *,
    max_uncompressed_bytes: int,
    max_zip_entries: int,
) -> None:
    with path.open("rb") as fh:
        magic = fh.read(4)
    if magic != b"PK\x03\x04":
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message="Tệp DOCX không phải định dạng ZIP hợp lệ.",
            status_code=415,
        )

    try:
        with zipfile.ZipFile(path, "r") as zf:
            infos = zf.infolist()
            if len(infos) > max_zip_entries:
                raise IngestionError(
                    ingestion_code=IngestionErrorCode.PARSE_FAILED,
                    message="Tệp DOCX vượt quá số lượng thành phần ZIP cho phép.",
                    status_code=422,
                )

            names: set[str] = set()
            total_uncompressed = 0
            for info in infos:
                name = info.filename
                if name.startswith("/") or ".." in Path(name).parts or "\\" in name:
                    raise IngestionError(
                        ingestion_code=IngestionErrorCode.INVALID_DOCX,
                        message="Tệp DOCX chứa đường dẫn giải nén không an toàn.",
                        status_code=422,
                    )
                if info.flag_bits & 0x1:
                    raise IngestionError(
                        ingestion_code=IngestionErrorCode.INVALID_DOCX,
                        message="Không hỗ trợ tệp DOCX được mã hóa.",
                        status_code=422,
                    )
                total_uncompressed += info.file_size
                if total_uncompressed > max_uncompressed_bytes:
                    raise IngestionError(
                        ingestion_code=IngestionErrorCode.PARSE_FAILED,
                        message="Kích thước giải nén của tệp DOCX vượt giới hạn an toàn.",
                        status_code=422,
                    )
                names.add(name)

            if not _REQUIRED_DOCX_ENTRIES.issubset(names):
                raise IngestionError(
                    ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
                    message="Tệp ZIP không phải cấu trúc Office DOCX hợp lệ.",
                    status_code=415,
                )

            content_types_bytes = zf.read("[Content_Types].xml")
            if (
                b"wordprocessingml" not in content_types_bytes
                and b"openxmlformats" not in content_types_bytes
            ):
                raise IngestionError(
                    ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
                    message="Tệp DOCX thiếu khai báo Content Types hợp lệ.",
                    status_code=415,
                )
    except IngestionError:
        raise
    except (zipfile.BadZipFile, OSError, ValueError) as exc:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.INVALID_DOCX,
            message="Tệp DOCX bị hỏng hoặc không thể đọc.",
            status_code=422,
        ) from exc


def _validate_utf8_text(path: Path) -> None:
    raw = path.read_bytes()
    if b"\x00" in raw:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message="Tệp văn bản chứa byte nhị phân (NUL) không hợp lệ.",
            status_code=415,
        )
    try:
        raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message="Tệp văn bản không phải mã hóa UTF-8 hợp lệ.",
            status_code=415,
        ) from exc


def validate_file_for_ingestion(
    path: Path,
    *,
    original_filename: str | None = None,
    max_upload_bytes: int = 20_971_520,
    max_docx_uncompressed_bytes: int = 104_857_600,
    max_docx_zip_entries: int = 2000,
) -> ValidatedFile:
    """Validate extension, file size, and magic-byte/structural content."""
    if not path.is_file():
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message="Không tìm thấy tệp cần xử lý.",
            status_code=422,
        )

    filename = validate_filename_safe(original_filename or path.name)
    ext = Path(filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
            message=f"Định dạng tệp '{ext or 'unknown'}' không được hỗ trợ.",
            status_code=415,
        )

    size_bytes = path.stat().st_size
    if size_bytes <= 0:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message="Tệp rỗng không có nội dung.",
            status_code=422,
        )
    if size_bytes > max_upload_bytes:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.UPLOAD_TOO_LARGE,
            message="Tệp vượt quá dung lượng tải lên tối đa.",
            status_code=413,
        )

    if ext == ".pdf":
        _validate_pdf_bytes(path)
    elif ext == ".docx":
        _validate_docx_zip(
            path,
            max_uncompressed_bytes=max_docx_uncompressed_bytes,
            max_zip_entries=max_docx_zip_entries,
        )
    elif ext in {".md", ".txt"}:
        _validate_utf8_text(path)

    return ValidatedFile(
        path=path,
        extension=ext,
        mime_type=ALLOWED_EXTENSIONS[ext],
        size_bytes=size_bytes,
    )
