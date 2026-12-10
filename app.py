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
