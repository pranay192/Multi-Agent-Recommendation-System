# utils.py

import requests

def get_ai_summary(prompt):
    """
    Send prompt to TinyLlama running locally via Ollama.
    """
    print("🧠 Sending to TinyLlama:", prompt)

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "tinyllama",
                "prompt": prompt,
                "stream": False
            }
        )
        response.raise_for_status()
        return response.json()["response"]
    except requests.exceptions.RequestException as e:
        print("❌ Error connecting to TinyLlama:", str(e))
        return "Error: Could not connect to TinyLlama."
