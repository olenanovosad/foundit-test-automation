"""Provide reusable database operations for test validation and cleanup."""

import sqlite3

from utils.paths import DB_PATH


def get_connection() -> sqlite3.Connection:
    """Check that the test database exists and establish a connection."""
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    return sqlite3.connect(DB_PATH)


def get_item_by_name(item_name: str) -> tuple | None:
    """Retrieve an item to verify that the application stored it correctly."""
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT item_name, category, campus, status
            FROM items
            WHERE item_name = ?
        """,
            (item_name,),
        )

        return cursor.fetchone()

    finally:
        # Close the connection even if the query fails.
        connection.close()


def delete_item_by_name(item_name: str) -> None:
    """Remove test-created items to keep tests repeatable."""
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("DELETE FROM items WHERE item_name = ?", (item_name,))

        connection.commit()

    finally:
        # Always release the database connection.
        connection.close()
