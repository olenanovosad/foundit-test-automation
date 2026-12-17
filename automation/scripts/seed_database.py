from pathlib import Path
import sqlite3


ROOT_PATH = Path(__file__).resolve().parent.parent.parent
DB_PATH = ROOT_PATH / "application" / "foundit-test.db"

print(ROOT_PATH)
print(DB_PATH.exists())

def seed_database() -> None:
    """Populate the test database with predefined records to support
repeatable automated search and filtering tests.
"""
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()
    items = [
    ("Black Laptop", "Electronics", "Burnaby", "found"),
    ("Laptop Charger", "Electronics", "Downtown", "lost"),
    ("Blue Jacket", "Clothing", "Burnaby", "found"),
    ("Water Bottle", "Bottles & containers", "Aerospace", "lost"),
    ("Silver Keys", "Keys & ID", "Downtown", "found"),
    ("Red Backpack", "Accessories", "Burnaby", "claimed"),
    ("USB Cable", "Electronics", "Burnaby", "deleted")
]
    cursor.execute("DELETE FROM items")
    cursor.executemany(
    """
    INSERT INTO items (item_name, category, campus, status)
    VALUES (?, ?, ?, ?)
    """,
    items
   )

    connection.commit()
    cursor.execute("SELECT COUNT(*) FROM items")
    count = cursor.fetchone()[0]

    print(f"Database seeded successfully: {count} items")
    
    connection.close()
    
    
    
    
if __name__ == "__main__":
    seed_database()  