"""Unicode NFC cleaning and whitespace normalization preserving accents, codes, and bullets."""

from __future__ import annotations

import re
import unicodedata

_MULTI_SPACE_RE = re.compile(r"[ \t\f\v]+")
_EXCESS_NEWLINES_RE = re.compile(r"\n{3,}")
_BOILERPLATE_PAGE_RE = re.compile(
    r"^(?:(?:page|trang)\s*\d+(?:\s*(?:/|of|trên)\s*\d+)?|\d+|table of contents|mục lục)\s*$",
    re.IGNORECASE,
)


def clean_text(text: str) -> str:
    """Normalize text to UTF-8 NFC and clean redundant whitespace without destroying structure."""
    normalized = unicodedata.normalize("NFC", text)
    normalized = normalized.replace("\r\n", "\n").replace("\r", "\n").replace("\u00a0", " ")
    lines = [_MULTI_SPACE_RE.sub(" ", line).strip() for line in normalized.split("\n")]
    joined = "\n".join(lines)
    joined = _EXCESS_NEWLINES_RE.sub("\n\n", joined)
    return joined.strip()


def is_boilerplate_short_page(text: str) -> bool:
    """Return True iff every non-empty line on a short PDF page is page-number/TOC boilerplate."""
    non_empty = [line.strip() for line in clean_text(text).splitlines() if line.strip()]
    if not non_empty:
        return True
    return all(_BOILERPLATE_PAGE_RE.match(line) is not None for line in non_empty)
