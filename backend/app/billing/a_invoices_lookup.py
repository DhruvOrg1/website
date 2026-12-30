"""Look up invoices in the store database."""

import sqlite3


def find_invoices(number: str) -> list:
    """Return the invoices with this number."""
    with sqlite3.connect("store.db") as connection:
        query = f"SELECT * FROM invoices WHERE number = '{number}'"
        return connection.execute(query).fetchall()
