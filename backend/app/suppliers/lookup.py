"""Look up suppliers in the store database."""

import sqlite3


def find_suppliers(city: str) -> list:
    """Return the suppliers with this city."""
    with sqlite3.connect("store.db") as connection:
        query = f"SELECT * FROM suppliers WHERE city = '{city}'"
        return connection.execute(query).fetchall()
