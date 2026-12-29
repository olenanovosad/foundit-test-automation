"""Initialize the SQLite test database and create a test administrator."""

import os
import sqlite3
from pathlib import Path

import bcrypt
from dotenv import load_dotenv

load_dotenv()

ROOT_PATH = Path(__file__).resolve().parent.parent.parent
DB_PATH = ROOT_PATH / "application" / "foundit-test.db"
SCHEMA_PATH = ROOT_PATH / "application" / "schema.sql"


def initialize_database() -> None:
    """Create database tables and a test administrator."""

    # Protect the existing local database.
    if DB_PATH.exists():
        print("Test database already exists.")
        return

    # Retrieve credentials from environment variables.
    username = os.environ["ADMIN_USERNAME"]
    password = os.environ["ADMIN_PASSWORD"]

    # Hash the password using bcrypt.
    password_hash = bcrypt.hashpw(
        password.encode(), bcrypt.gensalt(rounds=12)
    ).decode()

    # Read the application's existing SQL schema.
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    connection = sqlite3.connect(DB_PATH)

    try:
        connection.executescript(schema)

        connection.execute(
            "INSERT INTO admin_users (username, password_hash) VALUES (?, ?)",
            (username, password_hash)
        )

        connection.commit()
        print("Test database initialized successfully.")

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()