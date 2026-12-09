"""Split name-change captions between PDF fields and attachments."""

__all__ = ["split_one_line_name_caption", "split_two_line_name_caption"]


def split_one_line_name_caption(
    full_names: list[str],
    full_caption: str,
    limit: int,
    *,
    continuation_notice: str,
) -> tuple[str, list[str]]:
    """Return caption for PDF and any complete names left over."""
    if len(full_caption) <= limit:
        return full_caption, []
    if limit < len(continuation_notice):
        raise ValueError("The caption field is too short for the continuation notice.")

    for split_at in range(len(full_names) - 1, 0, -1):
        caption_with_notice = ", ".join(full_names[:split_at] + [continuation_notice])
        if len(caption_with_notice) <= limit:
            return caption_with_notice, full_names[split_at:]

    return continuation_notice, full_names[:]


def _split_at_word(text: str, limit: int) -> tuple[str, str]:
    if limit < 1:
        raise ValueError("The caption field must have room for text.")
    if len(text) <= limit:
        return text, ""
    split_at = text.rfind(" ", 0, limit + 1)
    if split_at <= 0:
        split_at = limit
    return text[:split_at].rstrip(), text[split_at:].lstrip()


def split_two_line_name_caption(
    full_caption: str,
    first_line_limit: int,
    second_line_limit: int,
    *,
    continuation_notice: str,
) -> tuple[str, str, str]:
    """Return two PDF lines and the text that goes in the attachment."""
    line_one, remainder = _split_at_word(full_caption, first_line_limit)
    if len(remainder) <= second_line_limit:
        return line_one, remainder, ""

    notice_with_space = " " + continuation_notice
    line_two, overflow = _split_at_word(
        remainder, second_line_limit - len(notice_with_space)
    )
    return line_one, line_two + notice_with_space, overflow
