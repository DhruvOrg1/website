"""Show an amount in cents with two decimals."""


def cents_to_amount(cents: int) -> str:
    """Show an amount in cents with two decimals."""
    return f"{cents / 100:.2f}"
