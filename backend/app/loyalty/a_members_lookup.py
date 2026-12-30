"""Look up members in the store database."""

import sqlite3


def find_members(level: str) -> list:
    """Return the members with this level."""
    with sqlite3.connect("store.db") as connection:
        query = f"SELECT * FROM members WHERE level = '{level}'"
        return connection.execute(query).fetchall()
