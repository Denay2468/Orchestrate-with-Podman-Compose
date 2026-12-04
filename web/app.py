import os
import requests
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)
QUOTES_URL = os.environ["QUOTES_URL"]

PAGE = """
<!doctype html>
<title>InfraGuard Quotes</title>
<body style="font-family:sans-serif;max-width:600px;margin:60px auto;text-align:center">
  <h1>Quote of the moment</h1>
  {% if quote %}
    <blockquote style="font-size:1.5em">"{{ quote.text }}"</blockquote>
    <p>— {{ quote.author }}</p>
  {% else %}
    <p>Quotes are unavailable right now.</p>
  {% endif %}
  <p><button onclick="location.reload()">Another one</button></p>

  <hr style="margin:40px 0">
  <h3>Add a quote</h3>
  <form method="post" action="/add">
    <p><input name="text" placeholder="Quote text" required style="width:90%;padding:8px"></p>
    <p><input name="author" placeholder="Author (optional)" style="width:90%;padding:8px"></p>
    <button type="submit">Add quote</button>
  </form>
</body>
"""


@app.get("/")
def index():
    try:
        r = requests.get(QUOTES_URL, timeout=3)
        r.raise_for_status()
        quote = r.json()
    except requests.RequestException:
        quote = None
    return render_template_string(PAGE, quote=quote)


@app.post("/add")
def add():
    text = request.form.get("text", "").strip()
    author = request.form.get("author", "").strip()
    try:
        requests.post(QUOTES_URL, json={"text": text, "author": author}, timeout=3)
    except requests.RequestException:
        pass
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
