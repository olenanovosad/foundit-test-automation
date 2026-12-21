"""Provide reusable database operations for test validation and cleanup."""

import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).resolve().parent.parent.parent
DB_PATH = ROOT_PATH / "application" / "foundit-test.db"

def get_item_by_name(item_name: str) -> tuple | None:
    """Retrieve an item from the test database by its name
    to verify that the application stored it correctly.
    """
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT item_name, category, campus, status
        FROM items
        WHERE item_name = ?
    """, (item_name,))

    record = cursor.fetchone()
    connection.close()

    return record

def delete_item_by_name(item_name: str) -> None:
    """Remove the item created during an automated test
    to keep the test database clean and repeatable.
    """
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("DELETE from items WHERE item_name = ?",(item_name,))
    connection.commit()
    connection.close()


