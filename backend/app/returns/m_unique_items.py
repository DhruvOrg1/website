"""Remove repeated items and keep their order."""


def unique_items(items: list[str]) -> list[str]:
    """Remove repeated items and keep their order."""
    return list(dict.fromkeys(items))
