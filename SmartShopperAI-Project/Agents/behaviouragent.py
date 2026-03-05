from datetime import datetime
import sqlite3
import os

DB_PATH = "Data/ecommerce.db"

USE_HF = os.getenv("USE_HF_TINYLLAMA", "0") == "1"

if USE_HF:
    from transformers import pipeline, AutoTokenizer
    HF_MODEL = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    _pipe = pipeline("text-generation", model=HF_MODEL, device_map="auto")
else:
    import ollama  # pip install ollama

class BehaviorAgent:
    def __init__(self, customer_id: str):
        self.customer_id = customer_id

    def get_customer_behavior_summary(self) -> str:
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM customers WHERE Customer_ID = ?", (self.customer_id,))
            customer = cur.fetchone()
            if not customer:
                return "Customer not found."

        prompt = f"""
Summarize this customer's behavior and preferences in 5-7 concise bullet points with 1 actionable insight:
- Age: {customer[5]}
- Gender: {customer[10]}
- Location: {customer[11]}
- Browsing History: {customer[8]}
- Purchase History: {customer[17]}
- Segment: {customer[12]}
- Average Order Value: ₹{customer[13]}
- Season: {customer[14]}
- Holiday: {customer[18]}
"""

        try:
            if USE_HF:
                # Apply chat template for HF chat model
                tok = _pipe.tokenizer
                chat = [{"role": "user", "content": prompt}]
                chat_prompt = tok.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)
                out = _pipe(chat_prompt, max_new_tokens=192, do_sample=True, temperature=0.5)
                summary = out["generated_text"].split(chat_prompt)[-1].strip()
            else:
                res = ollama.chat(model="tinyllama:chat", messages=[{"role": "user", "content": prompt}])
                summary = res["message"]["content"].strip()
        except Exception as e:
            summary = f"Unable to generate summary: {e}"

        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO behavior_summary (customer_id, summary, generated_on) VALUES (?, ?, ?)",
                (self.customer_id, summary, datetime.now())
            )
            conn.commit()
        return summary
