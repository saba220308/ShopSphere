
import sqlite3
from pathlib import Path

# Database file location
BASE_DIR = Path(__file__).resolve().parent

DATABASE = BASE_DIR / "shopsphere.db"


def get_db_connection():

    connection = sqlite3.connect(DATABASE)

    # Return rows as dictionaries
    connection.row_factory = sqlite3.Row

    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    return connection
