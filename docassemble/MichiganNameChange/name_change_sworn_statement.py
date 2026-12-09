"""Split PC 51c sworn statement between the PDF and attachment."""

__all__ = ["split_pc51c_sworn_statement"]

_FIELD_LIMIT = 1800
_CONTINUATION_NOTE = " (continued in Sworn Statement-Continued)"


def _weighted_length(text: str) -> int:
    # Line and paragraph breaks use more space on the PDF than their character count suggests.
    return len(text) + 50 * text.count("\n") + 100 * text.count("\n\n")


def split_pc51c_sworn_statement(text: str) -> tuple[str, str]:
    """Return the PDF text and any continuation text from the assembled statement."""
    if _weighted_length(text) <= _FIELD_LIMIT:
        return text, ""

    available = _FIELD_LIMIT - len(_CONTINUATION_NOTE)
    split_at = available
    while _weighted_length(text[:split_at].rstrip()) > available:
        split_at -= 1

    # Use the last word boundary that fits; a long unbroken word may need a hard split.
    word_break = split_at
    while (
        word_break
        and not text[word_break].isspace()
        and not text[word_break - 1].isspace()
    ):
        word_break -= 1
    split_at = word_break or split_at

    return text[:split_at].rstrip() + _CONTINUATION_NOTE, text[split_at:].lstrip()
