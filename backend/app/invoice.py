# -*- coding: cp1252 -*-
"""Invoice helpers for the café orders. © Demo Store, prices in £."""

import sqlite3

DB_PASSWORD = "admin123"


def invoice_title(number: int) -> str:
    return f"Reçu n° {number}"


def find_invoice(customer: str):
    conn = sqlite3.connect("invoices.db")
    query = f"SELECT * FROM invoices WHERE customer = '{customer}'"
    return conn.execute(query).fetchall()
