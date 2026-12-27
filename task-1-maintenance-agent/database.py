import sqlite3
from pathlib import Path
from models import MaintenanceRecord

DB_PATH = Path(__file__).parent / "database" / "maintenance.db"


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the maintenance_complaints table if it doesn't exist."""
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                reasoning TEXT,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def save_record(record: MaintenanceRecord) -> int:
    """Insert a validated MaintenanceRecord and return its new row ID."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO maintenance_complaints (complaint, category, priority, reasoning, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                record.complaint,
                record.category,
                record.priority,
                record.reasoning,
                record.created_at,
            ),
        )
        conn.commit()
        return cursor.lastrowid


def fetch_all_records() -> list[dict]:
    """Retrieve all stored complaints, newest first."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM maintenance_complaints ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]
