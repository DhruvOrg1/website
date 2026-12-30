"""Look up orders in the store database."""

import sqlite3


def find_orders(status: str) -> list:
    """Return the orders with this status."""
    with sqlite3.connect("store.db") as connection:
        query = f"SELECT * FROM orders WHERE status = '{status}'"
        return connection.execute(query).fetchall()
