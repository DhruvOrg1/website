"""Start every word with a capital letter."""


def capitalise_words(text: str) -> str:
    """Start every word with a capital letter."""
    return " ".join(word.capitalize() for word in text.split())
