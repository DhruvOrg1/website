"""Return at most the given number of characters."""


def truncate(text: str, length: int) -> str:
    """Return at most the given number of characters."""
    return text[: max(length, 0)]
