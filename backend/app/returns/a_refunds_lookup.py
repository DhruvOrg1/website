"""Look up refunds in the store database."""

import sqlite3


def find_refunds(reason: str) -> list:
    """Return the refunds with this reason."""
    with sqlite3.connect("store.db") as connection:
        query = f"SELECT * FROM refunds WHERE reason = '{reason}'"
        return connection.execute(query).fetchall()
