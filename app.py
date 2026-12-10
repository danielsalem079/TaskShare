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
