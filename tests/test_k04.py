from pathlib import Path
from src.k04_detection_store import DetectionStore

def test_insert_and_query(tmp_path: Path):
    db = tmp_path / "test.db"
    store = DetectionStore(str(db))
    try:
        row_id = store.insert({
            "ts_first": "2026-11-29T10:00:00",
            "ts_last": "2026-11-29T10:00:09",
            "src_ip": "1.1.1.1",
            "distinct_ports": 10,
        })
        assert row_id >= 1
        rows = list(store.query_all())
        assert len(rows) == 1
        assert rows[0]["distinct_port_count"] == 10
    finally:
        store.close()