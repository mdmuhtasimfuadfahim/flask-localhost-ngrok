"""Minimal Flask web app for the localhost + ngrok assignment."""

import os
import socket

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

APP_NAME = "Flask ngrok Demo"
APP_VERSION = "1.0.0"
STUDENT_NAME = os.environ.get("STUDENT_NAME", "M. Ataur Rahman")

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{ title }}</title>
  <style>
    body { font-family: system-ui, sans-serif; margin: 0; background: #0f1021; color: #f4f4fb;
           display: flex; min-height: 100vh; align-items: center; justify-content: center; }
    .card { background: #1a1b36; padding: 2.5rem 3rem; border-radius: 16px; max-width: 540px;
            box-shadow: 0 20px 60px rgba(0,0,0,.45); }
    h1 { margin-top: 0; color: #5148EA; }
    code { background: #0f1021; padding: .15rem .4rem; border-radius: 4px; }
    a { color: #8f87ff; }
    dt { font-weight: 600; margin-top: .75rem; }
    dd { margin: 0 0 0 0; color: #c9c9de; }
  </style>
</head>
<body>
  <div class="card">
    <h1>{{ heading }}</h1>
    {{ body|safe }}
    <p><a href="/">Home</a> · <a href="/about">About</a> · <a href="/health">Health</a></p>
  </div>
</body>
</html>"""


@app.route("/")
def home():
    body = f"""
    <p>Welcome! This Flask application is running on my local machine and is being
    exposed to the internet through an ngrok tunnel.</p>
    <p>Served by host <code>{socket.gethostname()}</code> on port
    <code>{os.environ.get('PORT', '5000')}</code>.</p>
    <p>Student: <strong>{STUDENT_NAME}</strong></p>
    """
    return render_template_string(
        PAGE, title=APP_NAME, heading="Hello from my local Flask app!", body=body
    )


@app.route("/about")
def about():
    body = f"""
    <dl>
      <dt>Application</dt><dd>{APP_NAME}</dd>
      <dt>Version</dt><dd>{APP_VERSION}</dd>
      <dt>Stack</dt><dd>Python 3 + Flask</dd>
      <dt>Purpose</dt><dd>Host a Python web application locally and expose it
          publicly with ngrok.</dd>
      <dt>Endpoints</dt><dd><code>/</code>, <code>/about</code>, <code>/health</code></dd>
      <dt>Local port</dt><dd>5000</dd>
      <dt>Author</dt><dd>{STUDENT_NAME}</dd>
    </dl>
    """
    return render_template_string(PAGE, title=f"About · {APP_NAME}", heading="About this app", body=body)


@app.route("/health")
def health():
    return jsonify(status="ok", app=APP_NAME, version=APP_VERSION)


if __name__ == "__main__":
    # 0.0.0.0 so the app is reachable on localhost, the machine's private IP, and via ngrok.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
