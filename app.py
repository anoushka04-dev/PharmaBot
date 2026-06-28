import webbrowser
import threading
import os

from dotenv import load_dotenv
def open_browser():
    webbrowser.open("index.html")
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")



@app.route("/ask", methods=["POST"])
def ask():

    question = request.json["question"]

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"

    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": API_KEY
    }

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": f"""
You are a pharmaceutical ingredient expert.

Answer questions about:
- active ingredients
- excipients
- formulation science
- FDA information
- stability
- mechanisms
- drug products

Question:
{question}
"""
                    }
                ]
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    data = response.json()

    answer = data["candidates"][0]["content"]["parts"][0]["text"]

    return jsonify({
        "answer": answer
    })

if __name__ == "__main__":
    threading.Timer(2, open_browser).start()
    app.run(port=5000)