import random
from flask import Flask, jsonify

app = Flask(__name__)

QUOTES = [
    {"text": "The best way to predict the future is to invent it.", "author": "Alan Kay"},
    {"text": "Simplicity is the soul of efficiency.", "author": "Austin Freeman"},
    {"text": "First, solve the problem. Then, write the code.", "author": "John Johnson"},
    {"text": "Make it work, make it right, make it fast.", "author": "Kent Beck"},
]

@app.get("/quote")
def quote():
    return jsonify(random.choice(QUOTES))

@app.get("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
