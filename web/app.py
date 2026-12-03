import os
import requests
from flask import Flask, render_template_string

app = Flask(__name__)
QUOTES_URL = os.environ["QUOTES_URL"]

PAGE = """
<!doctype html>
<title>InfraGuard Quotes</title>
<body style="font-family:sans-serif;max-width:600px;margin:80px auto;text-align:center">
  <h1>Quote of the moment</h1>
  {% if quote %}
    <blockquote style="font-size:1.5em">"{{ quote.text }}"</blockquote>
    <p>— {{ quote.author }}</p>
  {% else %}
    <p>Quotes are unavailable right now.</p>
  {% endif %}
  <button onclick="location.reload()">Another one</button>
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

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
