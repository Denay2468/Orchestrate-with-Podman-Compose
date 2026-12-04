import os
import psycopg2
from flask import Flask, jsonify, request

app = Flask(__name__)

SEED_QUOTES = [
    ("The best way to predict the future is to invent it.", "Alan Kay"),
    ("Simplicity is the soul of efficiency.", "Austin Freeman"),
    ("First, solve the problem. Then, write the code.", "John Johnson"),
    ("Make it work, make it right, make it fast.", "Kent Beck"),
]


def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=3,
    )


def init_db():
    conn = get_conn()
    with conn, conn.cursor() as cur:
        cur.execute(
            """CREATE TABLE IF NOT EXISTS quotes (
                   id SERIAL PRIMARY KEY,
                   text TEXT NOT NULL,
                   author TEXT NOT NULL DEFAULT 'Unknown'
               )"""
        )
        cur.execute("SELECT COUNT(*) FROM quotes")
        if cur.fetchone()[0] == 0:
            cur.executemany(
                "INSERT INTO quotes (text, author) VALUES (%s, %s)", SEED_QUOTES
            )
    conn.close()


@app.get("/quote")
def get_quote():
    conn = get_conn()
    with conn, conn.cursor() as cur:
        cur.execute("SELECT text, author FROM quotes ORDER BY random() LIMIT 1")
        row = cur.fetchone()
    conn.close()
    if row is None:
        return jsonify(error="no quotes found"), 404
    return jsonify(text=row[0], author=row[1])


@app.post("/quote")
def add_quote():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    author = (data.get("author") or "").strip() or "Unknown"
    if not text:
        return jsonify(error="text is required"), 400
    conn = get_conn()
    with conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO quotes (text, author) VALUES (%s, %s)", (text, author)
        )
    conn.close()
    return jsonify(text=text, author=author), 201


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
