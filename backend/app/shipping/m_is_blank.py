"""Tell whether a text has only spaces or nothing at all."""


def is_blank(text: str) -> bool:
    """Tell whether a text has only spaces or nothing at all."""
    return not text.strip()
