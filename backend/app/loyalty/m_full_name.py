"""Join a first and a last name with one space."""


def full_name(first: str, last: str) -> str:
    """Join a first and a last name with one space."""
    return f"{first.strip()} {last.strip()}".strip()
