"""Return the number of the last page. The page size must be positive."""


def last_page(total: int, page_size: int) -> int:
    """Return the number of the last page. The page size must be positive."""
    return max(1, -(-total // page_size))
