"""Look up customers in the store database."""

import sqlite3


def find_customers(email: str) -> list:
    """Return the customers with this email."""
    with sqlite3.connect("store.db") as connection:
        query = f"SELECT * FROM customers WHERE email = '{email}'"
        return connection.execute(query).fetchall()
