"""Persistent local experiment storage."""
import json
import os
import sqlite3
from pathlib import Path

DB = Path(os.environ.get("GRAVITECH_DB", "experiments.sqlite3"))

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE IF NOT EXISTS experiments (id INTEGER PRIMARY KEY, created_at TEXT DEFAULT CURRENT_TIMESTAMP, inputs TEXT NOT NULL, summary TEXT NOT NULL)")
    return conn

def save(inputs, result):
    summary = {k: v for k, v in result.items() if k != "points"}
    summary["final_point"] = result["points"][-1]
    conn = connect()
    try:
        with conn:
            cursor = conn.execute("INSERT INTO experiments(inputs, summary) VALUES (?, ?)", (json.dumps(inputs), json.dumps(summary)))
            return cursor.lastrowid
    finally:
        conn.close()

def history():
    conn = connect()
    try:
        return [{"id": r["id"], "created_at": r["created_at"], "inputs": json.loads(r["inputs"]), "summary": json.loads(r["summary"])} for r in conn.execute("SELECT * FROM experiments ORDER BY id DESC LIMIT 100")]
    finally:
        conn.close()
