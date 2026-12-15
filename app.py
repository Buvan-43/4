
import sqlite3
import bcrypt
import re
import os

from flask import Flask, request, redirect, session, render_template_string
from flask_wtf.csrf import CSRFProtect, generate_csrf
from markupsafe import escape

app = Flask(__name__)

# Secret key is used to protect sessions
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# Enable protection against CSRF attacks
CSRFProtect(app)


# Create database and users table
def create_database():
    con = sqlite3.connect("users.db")
    con.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)
    con.commit()
    con.close()


# Display a simple web page
def show_page(content):
    return render_template_string("""
        <html>
        <head>
            <title>Secure Login System</title>
            <style>
                body { font-family: Arial; text-align: center;
                       margin-top: 60px; }
                input { padding: 10px; margin: 8px; }
                button { padding: 10px 20px; }
            </style>
        </head>
        <body>
            <h2>Secure Login System</h2>
            {{ content|safe }}
        </body>
        </html>
    """, content=content)


# Registration page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        # Basic input validation
        if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
            return show_page("Username must be 3-20 letters, numbers or underscores.")

        if len(password) < 8:
            return show_page("Password must contain at least 8 characters.")

        # Hash the password using bcrypt
        hashed_password = bcrypt.hashpw(
            password.encode(), bcrypt.gensalt()
        )

        try:
            con = sqlite3.connect("users.db")

            # ? placeholders help prevent SQL injection
            con.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed_password)
            )

            con.commit()
            con.close()

            return redirect("/login")

        except sqlite3.IntegrityError:
            return show_page("Username already exists.")

    token = generate_csrf()
    return show_page(f"""
        <h3>Register</h3>
        <form method="POST">
            <input type="hidden" name="csrf_token" value="{token}">
            <input name="username" placeholder="Enter username" required><br>
            <input name="password" type="password"
                   placeholder="Enter password" required><br>
            <button type="submit">Register</button>
        </form>
        <a href="/login">Already have an account? Login</a>
    """)


# Login page
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]

        con = sqlite3.connect("users.db")
        user = con.execute(
            "SELECT id, password FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        con.close()

        # Check the entered password against the stored hash
        if user and bcrypt.checkpw(password.encode(), user[1]):
            session.clear()
            session["user_id"] = user[0]
            session["username"] = username
            return redirect("/home")

        return show_page("Invalid username or password.")

    token = generate_csrf()
    return show_page(f"""
        <h3>Login</h3>
        <form method="POST">
            <input type="hidden" name="csrf_token" value="{token}">
            <input name="username" placeholder="Enter username" required><br>
            <input name="password" type="password"
                   placeholder="Enter password" required><br>
            <button type="submit">Login</button>
        </form>
        <a href="/register">Create a new account</a>
    """)


# Home page (only after login)
@app.route("/home")
def home():

    if "user_id" not in session:
        return redirect("/login")

    username = escape(session["username"])
    token = generate_csrf()

    return show_page(f"""
        <h3>Welcome, {username}!</h3>
        <p>You have successfully logged in.</p>
        <form method="POST" action="/logout">
            <input type="hidden" name="csrf_token" value="{token}">
            <button type="submit">Logout</button>
        </form>
    """)


# Logout
@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
