"""Keep a number between a low and a high limit."""


def clamp(value: int, low: int, high: int) -> int:
    """Keep a number between a low and a high limit."""
    return max(low, min(value, high))
