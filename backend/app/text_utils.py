"""Small text helpers."""


def normalise_spaces(text: str) -> str:
    """Trim the text and replace repeated spaces with one space."""
    return " ".join(text.split())
