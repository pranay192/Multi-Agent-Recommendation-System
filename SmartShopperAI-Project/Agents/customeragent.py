import sqlite3

DB_PATH = "Data/ecommerce.db"

class CustomerAgent:
    def __init__(self, customer_id: str):
        self.customer_id = customer_id

    def get_customer_profile(self):
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM customers WHERE Customer_ID = ?", (self.customer_id,))
            return cur.fetchone()
