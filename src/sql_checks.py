import sqlite3
from pathlib import Path
DB_PATH = Path("db/analytics.db")

def get_connection():
	return sqlite3.connect(DB_PATH)

def table_exist(table_name: str) -> bool:
	conn= get_connection()
	cur = conn.cursor()
	cur.execute("""
        SELECT name FROM sqlite_master
        WHERE type IN ('table', 'view') AND name = ?
    """, (table_name,))
    result= cur.fetchone()
    conn.close()
    return result is not None


def get_row_count(table_name: str) -> int:
	conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT total_kwh
        FROM dashboard_metrics
        WHERE region = ?
    """, (region,))
    row= cur.fetchone()
    cinn.close()
    return row[0] if row else 0

def get_columns(table_name: str):
	conn= get_connection()
	cur= conn.cursor()
	cur.execute(f"PRAGMA table_info({table_name})")
	cols= [row[1] for row in cur.fetchall()]
	conn.close()
	return cols