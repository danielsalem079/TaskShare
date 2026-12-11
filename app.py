"""
TaskShare - a shared task management system.

Multiple users can create, view, update and delete tasks on one shared
board. Every change records which user made it.

Stack: Flask (backend), SQLite (storage).
"""
import os
import sqlite3
from datetime import datetime
from functools import wraps

from flask import (Flask, flash, g, redirect, render_template, request,
                   session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")
app.config["DATABASE"] = os.environ.get(
    "DATABASE", os.path.join(app.root_path, "taskshare.db"))

VALID_STATUSES = ["To do", "In progress", "Done"]
VALID_PRIORITIES = ["Low", "Medium", "High"]
MAX_TITLE_LENGTH = 100



def get_db():
    """Return one database connection per request, creating it if needed."""
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

@app.teardown_appcontext
def close_db(error=None):
    """Close the database connection at the end of every request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()

def init_db():
    """Create the tables if they do not exist yet."""
    db = get_db()
    db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS tasks (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT NOT NULL,
            description TEXT,
            status      TEXT NOT NULL DEFAULT 'To do',
            priority    TEXT NOT NULL DEFAULT 'Medium',
            due_date    TEXT,
            assigned_to INTEGER REFERENCES users(id) ON DELETE SET NULL,
            created_by  INTEGER NOT NULL REFERENCES users(id),
            updated_by  INTEGER REFERENCES users(id),
            created_at  TEXT NOT NULL,
            updated_at  TEXT NOT NULL
        );
    """)
    db.commit()


def now():
    """Current time as a readable string (stored in the database)."""
    return datetime.now().strftime("%Y-%m-%d %H:%M")

def login_required(view):
    """Decorator: send users to the login page if they are not logged in."""
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "user_id" not in session:
            flash("Log in to see the task board.")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped_view

@app.route("/register", methods=["GET", "POST"])
def register():
    """Create a new user account."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if len(username) < 3:
            flash("Usernames need at least 3 characters.")
        elif len(password) < 6:
            flash("Passwords need at least 6 characters.")
        else:
            try:
                db = get_db()
                db.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, generate_password_hash(password)))
                db.commit()
                flash("Account created. Log in to continue.")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("That username is taken. Try another.")
    return render_template("auth.html", mode="register")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log an existing user in."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = get_db().execute(
            "SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("home"))
        flash("Username or password is wrong.")
    return render_template("auth.html", mode="login")
  

@app.route("/logout")
def logout():
    """Log the current user out."""
    session.clear()
    return redirect(url_for("login"))
  
def get_all_users():
    """List all users, used for the 'assign to' dropdown."""
    return get_db().execute(
        "SELECT id, username FROM users ORDER BY username").fetchall()

def validate_task_form(form):
    """
    Check the submitted task form.
    Returns (clean_data, errors). If errors is empty the data is safe to save.
    """
    errors = []
    title = form.get("title", "").strip()
    description = form.get("description", "").strip()
    status = form.get("status", "To do")
    priority = form.get("priority", "Medium")
    due_date = form.get("due_date", "").strip() or None
    assigned_to = form.get("assigned_to") or None

    if not title:
        errors.append("Give the task a title.")
    elif len(title) > MAX_TITLE_LENGTH:
        errors.append(f"Keep the title under {MAX_TITLE_LENGTH} characters.")
    if status not in VALID_STATUSES:
        errors.append("Choose a valid status.")
    if priority not in VALID_PRIORITIES:
        errors.append("Choose a valid priority.")
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            errors.append("Enter the due date as YYYY-MM-DD.")
    if assigned_to is not None:
        user = get_db().execute(
            "SELECT id FROM users WHERE id = ?", (assigned_to,)).fetchone()
        if user is None:
            errors.append("That team member does not exist.")

    data = {"title": title, "description": description, "status": status,
            "priority": priority, "due_date": due_date,
            "assigned_to": assigned_to}
    return data, errors

@app.route("/")
@login_required
def home():
    """Temporary home page: proves login works. Replaced by the board later."""
    return render_template("base.html")


with app.app_context():
    init_db()

if __name__ == "__main__":
    app.run(debug=True)
