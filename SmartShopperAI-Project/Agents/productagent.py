import sqlite3

DB_PATH = "Data/ecommerce.db"

class ProductAgent:
    def get_top_products(self, limit: int = 5):
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            cur.execute("""
                SELECT * FROM products
                ORDER BY Probability_of_Recommendation DESC
                LIMIT ?
            """, (limit,))
            return cur.fetchall()
