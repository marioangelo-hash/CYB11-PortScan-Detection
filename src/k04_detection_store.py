"""K-04 Detection Store. SQLite untuk hasil deteksi."""
import sqlite3
from pathlib import Path
from typing import Dict, Iterator

SCHEMA = """
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts_first TEXT NOT NULL,
    ts_last  TEXT NOT NULL,
    src_ip   TEXT NOT NULL,
    distinct_port_count INTEGER NOT NULL,
    rule_id  TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""

class DetectionStore:
    def __init__(self, db_path: str):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.conn.executescript(SCHEMA)

    def insert(self, alert: Dict) -> int:
        cur = self.conn.execute(
            "INSERT INTO alerts (ts_first, ts_last, src_ip, distinct_port_count, rule_id, created_at) "
            "VALUES (?, ?, ?, ?, ?, datetime('now'))",
            (alert["ts_first"], alert["ts_last"], alert["src_ip"],
             alert["distinct_ports"], "port_scan_threshold"),
        )
        self.conn.commit()
        return cur.lastrowid

    def query_all(self) -> Iterator[Dict]:
        cur = self.conn.execute(
            "SELECT id, ts_first, ts_last, src_ip, distinct_port_count, rule_id, created_at FROM alerts"
        )
        for row in cur.fetchall():
            yield dict(zip(["id", "ts_first", "ts_last", "src_ip",
                            "distinct_port_count", "rule_id", "created_at"], row))

    def close(self):
        self.conn.close()