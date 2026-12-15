import json
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any
from .config import settings

def _db_path() -> str:
    path = settings.sonu_database_path
    return path.removeprefix('sqlite:///') if path.startswith('sqlite:///') else path

@contextmanager
def connection():
    path = _db_path()
    if path != ':memory:':
        Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()

def init_db() -> None:
    with connection() as conn:
        conn.executescript('''
        CREATE TABLE IF NOT EXISTS research_records (
          id TEXT PRIMARY KEY, record_type TEXT NOT NULL, name TEXT NOT NULL,
          market TEXT NOT NULL, source_name TEXT NOT NULL, source_url TEXT,
          captured_at TEXT NOT NULL, last_verified_at TEXT, evidence_summary TEXT NOT NULL,
          confidence REAL NOT NULL, verification_status TEXT NOT NULL, payload_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS approvals (
          id TEXT PRIMARY KEY, action_type TEXT NOT NULL, payload_json TEXT NOT NULL,
          status TEXT NOT NULL, requested_at TEXT NOT NULL, reviewed_at TEXT, reviewer_note TEXT
        );
        CREATE TABLE IF NOT EXISTS audit_events (
          id INTEGER PRIMARY KEY AUTOINCREMENT, event_type TEXT NOT NULL,
          entity_id TEXT, details_json TEXT NOT NULL, created_at TEXT NOT NULL
        );''')

def insert_record(table: str, values: dict[str, Any]) -> None:
    if table not in {'research_records', 'approvals'}:
        raise ValueError('Unsupported table')
    keys = list(values)
    with connection() as conn:
        conn.execute(f"INSERT INTO {table} ({', '.join(keys)}) VALUES ({', '.join('?' for _ in keys)})",
                     [json.dumps(v) if isinstance(v, (dict, list)) else v for v in values.values()])

def fetch_all(query: str, params: tuple = ()) -> list[dict[str, Any]]:
    with connection() as conn:
        rows = conn.execute(query, params).fetchall()
    return [dict(row) for row in rows]

def execute(query: str, params: tuple = ()) -> None:
    with connection() as conn:
        conn.execute(query, params)

def audit(event_type: str, entity_id: str | None, details: dict[str, Any], created_at: str) -> None:
    with connection() as conn:
        conn.execute('INSERT INTO audit_events(event_type, entity_id, details_json, created_at) VALUES(?,?,?,?)',
                     (event_type, entity_id, json.dumps(details), created_at))
