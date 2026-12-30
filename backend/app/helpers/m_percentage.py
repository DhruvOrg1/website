"""Return how many percent of the whole the part is, or 0 for an empty whole."""


def percentage(part: float, whole: float) -> float:
    """Return how many percent of the whole the part is, or 0 for an empty whole."""
    return 0.0 if whole == 0 else part / whole * 100
