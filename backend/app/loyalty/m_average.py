"""Return the average, or 0 for an empty list."""


def average(numbers: list[float]) -> float:
    """Return the average, or 0 for an empty list."""
    return sum(numbers) / len(numbers) if numbers else 0.0
