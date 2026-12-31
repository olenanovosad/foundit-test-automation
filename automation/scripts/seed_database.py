"""Populate the test database with predefined test data."""

from utils.database import get_connection


def seed_database() -> None:
    """Prepare consistent test data for repeatable automated tests."""

    items = [
        ("Black Laptop", "Electronics", "Burnaby", "found"),
        ("Laptop Charger", "Electronics", "Downtown", "lost"),
        ("Blue Jacket", "Clothing", "Burnaby", "found"),
        ("Water Bottle", "Bottles & containers", "Aerospace", "lost"),
        ("Silver Keys", "Keys & ID", "Downtown", "found"),
        ("Red Backpack", "Accessories", "Burnaby", "claimed"),
        ("USB Cable", "Electronics", "Burnaby", "deleted"),
    ]

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Reset the test data before inserting predefined records.
        cursor.execute("DELETE FROM items")

        # Insert multiple records using a parameterized SQL query.
        cursor.executemany(
            """
            INSERT INTO items (item_name, category, campus, status)
            VALUES (?, ?, ?, ?)
        """,
            items,
        )

        connection.commit()

        # Verify the number of inserted records.
        cursor.execute("SELECT COUNT(*) FROM items")
        count = cursor.fetchone()[0]

        print(f"Database seeded successfully: {count} items")

    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()
