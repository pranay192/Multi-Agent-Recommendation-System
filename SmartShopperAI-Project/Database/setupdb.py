import os
import sqlite3

def create_tables():
    # Make sure the Data folder exists
    os.makedirs("Data", exist_ok=True)

    # Connect to SQLite DB
    conn = sqlite3.connect("Data/ecommerce.db")
    cursor = conn.cursor()

    # Create tables...
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER,
            gender TEXT,
            location TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            popularity_score INTEGER
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS browsing_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            product_id INTEGER,
            timestamp TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            product_id INTEGER,
            recommended_on TEXT
        )
    ''')
        # Behavior summary table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS behavior_summary (
            customer_id TEXT,
            summary TEXT,
            generated_on TEXT
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
