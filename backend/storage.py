
import sqlite3
import json

DB_NAME = "fydpforge.db"


def initialize_database():
    connection = sqlite3.connect(DB_NAME)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS app_storage (
            storage_key TEXT PRIMARY KEY,
            storage_value TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_data(key, data):
    connection = sqlite3.connect(DB_NAME)

    connection.execute(
        """
        INSERT OR REPLACE INTO app_storage
        (storage_key, storage_value)
        VALUES (?, ?)
        """,
        (key, json.dumps(data))
    )

    connection.commit()
    connection.close()


def load_data(key, default=None):
    connection = sqlite3.connect(DB_NAME)

    result = connection.execute(
        "SELECT storage_value FROM app_storage WHERE storage_key = ?",
        (key,)
    ).fetchone()

    connection.close()

    if result:
        return json.loads(result[0])

    return default if default is not None else {}
