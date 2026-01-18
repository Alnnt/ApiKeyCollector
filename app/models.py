import sqlite3
from datetime import datetime
from typing import List, Dict

DATABASE_DEFAULT_PATH = 'data/api_keys.db'

CREATE_TABLE_SQL = '''
CREATE TABLE IF NOT EXISTS api_keys (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    api_key TEXT NOT NULL,
    nickname TEXT,
    note TEXT,
    created_at TEXT NOT NULL
);
'''


def get_connection(db_path: str):
    conn = sqlite3.connect(db_path, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str):
    # Create parent dir if needed
    parent = None
    try:
        parent = __import__('os').path.dirname(db_path)
        if parent:
            __import__('os').makedirs(parent, exist_ok=True)
    except Exception:
        pass
    conn = get_connection(db_path)
    cur = conn.cursor()
    cur.execute(CREATE_TABLE_SQL)
    conn.commit()
    conn.close()


def insert_api_key(db_path: str, api_key: str, nickname: str = None, note: str = None) -> int:
    conn = get_connection(db_path)
    cur = conn.cursor()
    created_at = datetime.utcnow().isoformat() + 'Z'
    cur.execute('INSERT INTO api_keys (api_key, nickname, note, created_at) VALUES (?, ?, ?, ?)',
                (api_key, nickname, note, created_at))
    conn.commit()
    rowid = cur.lastrowid
    conn.close()
    return rowid


def list_api_keys(db_path: str) -> List[Dict]:
    conn = get_connection(db_path)
    cur = conn.cursor()
    cur.execute('SELECT id, api_key, nickname, note, created_at FROM api_keys ORDER BY created_at DESC')
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]

