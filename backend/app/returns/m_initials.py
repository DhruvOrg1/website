"""Return the first letter of each word in upper case."""


def initials(name: str) -> str:
    """Return the first letter of each word in upper case."""
    return "".join(word[0].upper() for word in name.split())
