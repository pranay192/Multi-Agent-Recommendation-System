import pandas as pd
import sqlite3
import os

def load_customers():
    # Step 1: Build and check the file path
    customer_file = os.path.join("Data", "customer_data_collection.csv")
    print("Looking for customer file at:", os.path.abspath(customer_file))

    if not os.path.exists(customer_file):
        print("ERROR: 'customer_data_collection.csv' not found in /Data folder.")
        print("Available files in /Data:", os.listdir("Data"))
        return

    # Step 2: Load CSV
    df = pd.read_csv(customer_file)
    print(f"Loaded {len(df)} customers.")

    # Step 3: Insert into SQLite
    conn = sqlite3.connect("Data/ecommerce.db")
    df.to_sql("customers", conn, if_exists="replace", index=False)
    conn.close()
    print("Customers loaded into database.\n")


def load_products():
    # Step 1: Build and check the file path
    product_file = os.path.join("Data", "product_recommendation_data.csv")
    print("Looking for product file at:", os.path.abspath(product_file))

    if not os.path.exists(product_file):
        print("ERROR: 'product_recommendation_data.csv' not found in /Data folder.")
        print("📂 Available files in /Data:", os.listdir("Data"))
        return

    # Step 2: Load CSV
    df = pd.read_csv(product_file)
    print(f"Loaded {len(df)} products.")

    # Step 3: Insert into SQLite
    conn = sqlite3.connect("Data/ecommerce.db")
    df.to_sql("products", conn, if_exists="replace", index=False)
    conn.close()
    print("Products loaded into database.\n")


if __name__ == "__main__":
    load_customers()
    load_products()
