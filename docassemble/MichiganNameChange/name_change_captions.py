"""Split name-change captions between PDF fields and attachments."""

__all__ = ["split_one_line_name_caption"]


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