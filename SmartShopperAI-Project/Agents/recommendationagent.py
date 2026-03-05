import sqlite3
import ast
from datetime import datetime

from Agents.customeragent import CustomerAgent

DB_PATH = "Data/ecommerce.db"

class RecommendationAgent:
    def recommend_to_customer(self, customer_id: str):
        profile = CustomerAgent(customer_id).get_customer_profile()
        if not profile:
            print("❌ Customer not found.")
            return []

        browsing_raw = profile[8] or "[]"
        try:
            browsing_categories = ast.literal_eval(browsing_raw)
            if not isinstance(browsing_categories, list):
                browsing_categories = []
        except Exception:
            browsing_categories = []

        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM products")
            all_products = cur.fetchall()

        matched_products = [
            p for p in all_products
            if (p[5] in browsing_categories) or (p[10] in browsing_categories)
        ]

        if not matched_products:
            matched_products = all_products

        try:
            matched_products.sort(key=lambda x: float(x[15]), reverse=True)
        except Exception:
            pass

        top_products = matched_products[:5]
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            for p in top_products:
                cur.execute(
                    "INSERT INTO recommendations (customer_id, product_id, recommended_on) VALUES (?, ?, ?)",
                    (customer_id, p, datetime.now())
                )
            conn.commit()

        return top_products
