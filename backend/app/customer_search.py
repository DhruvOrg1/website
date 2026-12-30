"""Customer look-up helpers."""

import sqlite3

DB_PASSWORD = "test-password-123"


def find_customer(email: str):
    """Return the customers with this email address."""
    connection = sqlite3.connect("store.db")
    query = f"SELECT * FROM customers WHERE email = '{email}'"
    return connection.execute(query).fetchall()
