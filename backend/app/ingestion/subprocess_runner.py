"""Parser registry and isolated spawn-subprocess runner with timeout & rlimit (§5.2)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

from app.ingestion.models import IngestionError, IngestionErrorCode, ParsedDocument
from app.ingestion.parsers.base import DocumentParser, ParseLimits
from app.ingestion.parsers.docx import DocxDocumentParser
from app.ingestion.parsers.pdf import PdfDocumentParser
from app.ingestion.parsers.text import TextDocumentParser
from app.ingestion.validation import validate_file_for_ingestion

_SAFE_ENV_KEYS: tuple[str, ...] = ("PATH", "LANG", "LC_ALL", "TMPDIR", "HOME", "PYTHONPATH")


def get_parser_for_extension(extension: str) -> DocumentParser:
    """Return the registered DocumentParser for a validated lowercase extension."""
    ext = extension.lower()
    if ext == ".pdf":
        return PdfDocumentParser()
    if ext == ".docx":
        return DocxDocumentParser()
    if ext == ".md":
        return TextDocumentParser(is_markdown=True)
    if ext == ".txt":
        return TextDocumentParser(is_markdown=False)
    raise IngestionError(
        ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
        message=f"Định dạng '{ext}' không được hỗ trợ.",
        status_code=415,
    )


def parse_file_direct(
    path: Path,
    *,
    original_filename: str | None = None,
    limits: ParseLimits | None = None,
) -> ParsedDocument:
    """Validate and parse a document directly in-process."""
    effective_limits = limits or ParseLimits()
    validated = validate_file_for_ingestion(
        path,
        original_filename=original_filename,
        max_upload_bytes=effective_limits.max_upload_bytes,
        max_docx_uncompressed_bytes=effective_limits.max_docx_uncompressed_bytes,
        max_docx_zip_entries=effective_limits.max_docx_zip_entries,
    )
    parser = get_parser_for_extension(validated.extension)
    return parser.parse(validated.path, effective_limits)


def _minimal_subprocess_env() -> dict[str, str]:
    """Strip secrets/DB/API keys before spawning isolated parser subprocess (§6.1.2)."""
    env = {key: os.environ[key] for key in _SAFE_ENV_KEYS if key in os.environ}
    backend_dir = str(Path(__file__).resolve().parents[2])
    existing_pp = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = f"{backend_dir}{os.pathsep}{existing_pp}" if existing_pp else backend_dir
    env["PYTHONUTF8"] = "1"
    return env


def parse_file_isolated(
    path: Path,
    *,
    original_filename: str | None = None,
    limits: ParseLimits | None = None,
    timeout_seconds: int = 30,
    max_memory_mb: int = 512,
) -> ParsedDocument:
    """Execute validation & parsing in an isolated subprocess with timeout and rlimit."""
    effective_limits = limits or ParseLimits()
    payload = {
        "path": str(path.resolve()),
        "original_filename": original_filename or path.name,
        "max_upload_bytes": effective_limits.max_upload_bytes,
        "max_document_pages": effective_limits.max_document_pages,
        "max_docx_uncompressed_bytes": effective_limits.max_docx_uncompressed_bytes,
        "max_docx_zip_entries": effective_limits.max_docx_zip_entries,
        "max_extracted_text_bytes": effective_limits.max_extracted_text_bytes,
        "max_memory_mb": max_memory_mb,
        "timeout_seconds": timeout_seconds,
    }

    cmd = [sys.executable, "-m", "app.ingestion.subprocess_runner"]
    try:
        proc = subprocess.run(  # noqa: S603
            cmd,
            input=json.dumps(payload).encode("utf-8"),
            capture_output=True,
            timeout=timeout_seconds,
            env=_minimal_subprocess_env(),
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_TIMEOUT,
            message=f"Quá thời gian phân tích tệp ({timeout_seconds}s).",
            status_code=422,
            is_retriable=False,
        ) from exc

    max_ipc_bytes = effective_limits.max_extracted_text_bytes + 2_097_152
    if len(proc.stdout) > max_ipc_bytes:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message="Kết quả phân tích tệp vượt giới hạn bộ đệm IPC.",
            status_code=422,
        )

    if not proc.stdout:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message="Tiến trình phân tích tệp kết thúc bất thường.",
            status_code=422,
        )

    try:
        envelope: dict[str, Any] = json.loads(proc.stdout.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message="Không thể đọc kết quả từ tiến trình phân tích tệp.",
            status_code=422,
        ) from exc

    if not envelope.get("ok"):
        err = envelope.get("error", {})
        raw_code = str(err.get("ingestion_code", IngestionErrorCode.PARSE_FAILED.value))
        try:
            code = IngestionErrorCode(raw_code)
        except ValueError:
            code = IngestionErrorCode.PARSE_FAILED
        raise IngestionError(
            ingestion_code=code,
            message=str(err.get("message", "Lỗi phân tích tệp.")),
            status_code=int(err.get("status_code", 422)),
            is_retriable=False,
        )

    return ParsedDocument.model_validate(envelope["document"])


def _apply_resource_limits(max_memory_mb: int, timeout_seconds: int) -> None:
    try:
        import resource

        cpu_cap = max(timeout_seconds, 5)
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_cap, cpu_cap))
        # On Linux RLIMIT_AS bounds virtual address space cleanly; on macOS ARM64 Python
        # reserves >512MB virtual memory for shared dyld cache, so apply RLIMIT_AS on Linux only.
        if sys.platform.startswith("linux") and max_memory_mb > 0:
            mem_bytes = max_memory_mb * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (mem_bytes, mem_bytes))
    except (ImportError, OSError, ValueError):
        return


def _child_main() -> int:
    try:
        req = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        _apply_resource_limits(
            max_memory_mb=int(req.get("max_memory_mb", 512)),
            timeout_seconds=int(req.get("timeout_seconds", 30)),
        )
        limits = ParseLimits(
            max_upload_bytes=int(req["max_upload_bytes"]),
            max_document_pages=int(req["max_document_pages"]),
            max_docx_uncompressed_bytes=int(req["max_docx_uncompressed_bytes"]),
            max_docx_zip_entries=int(req["max_docx_zip_entries"]),
            max_extracted_text_bytes=int(req["max_extracted_text_bytes"]),
        )
        doc = parse_file_direct(
            Path(req["path"]),
            original_filename=req.get("original_filename"),
            limits=limits,
        )
        out = {"ok": True, "document": doc.model_dump(mode="json")}
        sys.stdout.write(json.dumps(out, ensure_ascii=False))
        return 0
    except IngestionError as exc:
        out = {
            "ok": False,
            "error": {
                "ingestion_code": exc.ingestion_code.value,
                "message": exc.message,
                "status_code": exc.status_code,
            },
        }
        sys.stdout.write(json.dumps(out, ensure_ascii=False))
        return 1
    except Exception as exc:
        out = {
            "ok": False,
            "error": {
                "ingestion_code": IngestionErrorCode.PARSE_FAILED.value,
                "message": f"Lỗi phân tích nội bộ ({type(exc).__name__}).",
                "status_code": 422,
            },
        }
        sys.stdout.write(json.dumps(out, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(_child_main())
