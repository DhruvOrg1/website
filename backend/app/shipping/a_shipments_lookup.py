"""Look up shipments in the store database."""

import sqlite3


def find_shipments(country: str) -> list:
    """Return the shipments with this country."""
    with sqlite3.connect("store.db") as connection:
        query = f"SELECT * FROM shipments WHERE country = '{country}'"
        return connection.execute(query).fetchall()
