import streamlit as st
import pandas as pd
import sqlite3
import ast
from Utils.utils import get_ai_summary  # Ensure utils.py has this function

st.set_page_config(page_title="SmartShopperAI", layout="wide")
st.title("🛒 SmartShopper AI")

# ---------------- Sidebar: Dataset Views ---------------- #
st.sidebar.title("📂 View Datasets")

show_customers = st.sidebar.checkbox("Show Customer Dataset")
show_products = st.sidebar.checkbox("Show Product Dataset")

if show_customers:
    st.subheader("👥 Customer Dataset")
    try:
        customers_df = pd.read_csv("Data/customer_data_collection.csv")
        st.dataframe(customers_df)
    except Exception as e:
        st.warning("Customer dataset not found.")
        st.text(str(e))

if show_products:
    st.subheader("📦 Product Dataset")
    try:
        products_df = pd.read_csv("Data/product_recommendation_data.csv")
        st.dataframe(products_df)
    except Exception as e:
        st.warning("Product dataset not found.")
        st.text(str(e))

# ---------------- Search Products ---------------- #
st.subheader("🔎 Search Product Catalog")
search_query = st.text_input("Enter keyword/category (e.g., Fashion, Smartphone):")

if search_query:
    conn = sqlite3.connect("Data/ecommerce.db")
    cursor = conn.cursor()
    query = """
        SELECT * FROM products
        WHERE Category LIKE ? OR Subcategory LIKE ? OR Brand LIKE ?
        LIMIT 50
    """
    cursor.execute(query, (f"%{search_query}%",) * 3)
    results = cursor.fetchall()
    conn.close()

    st.write(f"Top {len(results)} results:")
    for r in results:
        st.write(f"{r[1]} → {r[2]} | ₹{r[3]} | Brand: {r[4]} | Rating: {r[6]}")

# ---------------- AI Behavior Summary ---------------- #
st.subheader("🧠 AI Behavior Summary")
customer_id = st.text_input("Enter Customer ID for behavior summary:")

if customer_id:
    conn = sqlite3.connect("Data/ecommerce.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers WHERE customerID=?", (customer_id,))
    profile = cursor.fetchone()
    conn.close()

    if profile:
        prompt = f"""Customer Browsing History: {profile[4]}\nCustomer Purchases: {profile[5]}\nGenerate summary..."""
        print("🧠 Sending to TinyLlama:", prompt)

        try:
            ai_summary = get_ai_summary(prompt)
            st.write(ai_summary)
        except Exception as e:
            st.error("Failed to get AI response")
            st.text(str(e))
    else:
        st.warning("Customer not found.")

# ---------------- Chart: Browsing Category Frequency ---------------- #
st.subheader("📊 Browsing Category Frequency")
if customer_id and profile:
    try:
        browsing_list = ast.literal_eval(profile[4])  # Convert string to list
        freq = {cat: browsing_list.count(cat) for cat in set(browsing_list)}
        st.bar_chart(freq)
    except Exception as e:
        st.warning("Could not plot browsing history. Check format.")
        st.text(str(e))
# ---------------- Custom AI Chat Assistant ---------------- #
st.markdown("---")
st.subheader("💬 Ask SmartShopper AI")

user_prompt = st.text_area("Type your question here (e.g., What should I gift a book lover?)")

if st.button("Ask AI"):
    if user_prompt.strip():
        with st.spinner("Thinking... 🤖"):
            try:
                response = get_ai_summary(user_prompt)
                st.markdown("**🧠 SmartShopper AI says:**")
                st.success(response)
            except Exception as e:
                st.error("❌ Failed to connect to TinyLlama.")
                st.text(str(e))
    else:
        st.warning("⚠️ Please enter a question or prompt.")



