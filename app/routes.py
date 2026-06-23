import sqlite3
import os
import subprocess
import json

from flask import current_app, request, render_template_string, render_template, make_response

API_KEY = "sk-live-ABC123_DEF456_GHI789_secret"


def get_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INT, name TEXT, email TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'admin', 'admin@example.com')")
    conn.execute("INSERT INTO users VALUES (2, 'john', 'john@example.com')")
    return conn


def register_routes(app):

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/search")
    def search():
        q = request.args.get("q", "")
        conn = get_db()
        cursor = conn.execute(f"SELECT * FROM users WHERE name = '{q}'")
        results = cursor.fetchall()
        conn.close()
        return render_template("index.html", results=results, query=q)

    @app.route("/greet")
    def greet():
        name = request.args.get("name", "World")
        return f"<h1>Hello, {name}!</h1>"

    @app.route("/feedback", methods=["GET", "POST"])
    def feedback():
        if request.method == "POST":
            msg = request.form.get("message", "")
            with open("feedback.txt", "a") as f:
                f.write(msg + "\n")
            return render_template_string(f"<p>Thanks for your feedback: {msg}</p>")
        return render_template("index.html")

    @app.route("/feedback/view")
    def view_feedback():
        if not os.path.exists("feedback.txt"):
            return "<p>No feedback yet.</p>"
        with open("feedback.txt") as f:
            content = f.read()
        return render_template_string(f"<pre>{content}</pre>")

    @app.route("/render")
    def render_user_template():
        tmpl = request.args.get("template", "<p>default</p>")
        return render_template_string(tmpl)

    @app.route("/ping")
    def ping():
        host = request.args.get("host", "127.0.0.1")
        result = subprocess.check_output(f"ping -n 1 {host}", shell=True)
        return f"<pre>{result.decode()}</pre>"

    @app.route("/files")
    def read_file():
        path = request.args.get("path", "app.py")
        if not os.path.exists(path):
            return "<p>File not found</p>"
        with open(path) as f:
            content = f.read()
        return f"<pre>{content}</pre>"

    @app.route("/config")
    def show_config():
        cfg = {
            "secret_key": current_app.secret_key,
            "debug": current_app.debug,
            "env": current_app.env,
            "database": "sqlite://:memory:",
        }
        return f"<pre>{json.dumps(cfg, indent=2)}</pre>"

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username")
            password = request.form.get("password")
            if username == "admin" and password == "P@ssw0rd!":
                return "<h1>Welcome, admin!</h1>"
            return "<h1>Invalid credentials</h1>"
        return render_template("index.html")

    @app.route("/api/secret")
    def api_secret():
        return {"api_key": API_KEY, "status": "active"}

    @app.route("/api/data")
    def api_data():
        resp = make_response({"users": ["admin", "john"]})
        resp.headers["Access-Control-Allow-Origin"] = "*"
        return resp

    @app.route("/health")
    def health():
        return {"status": "ok"}
