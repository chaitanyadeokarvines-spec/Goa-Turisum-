"""
create_database.py
-------------------
Run this file ONCE to create/rebuild the goa_tourism.db SQLite database
from schema.sql (creates tables + inserts sample Goa tourism data).
"""

import sqlite3
import os

DB_NAME = "goa_tourism.db"
SCHEMA_FILE = "schema.sql"

def create_database():
    # Remove old database if it exists, so we always start fresh
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        print(f"Old '{DB_NAME}' removed.")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    with open(SCHEMA_FILE, "r", encoding="utf-8") as f:
        sql_script = f.read()

    cursor.executescript(sql_script)
    conn.commit()

    # quick sanity check
    cursor.execute("SELECT COUNT(*) FROM Places")
    place_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM Categories")
    cat_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM Reviews")
    review_count = cursor.fetchone()[0]

    conn.close()

    print(f"Database '{DB_NAME}' created successfully!")
    print(f"  -> {cat_count} categories")
    print(f"  -> {place_count} places")
    print(f"  -> {review_count} reviews")

if __name__ == "__main__":
    create_database()
