from src.k02_detection_engine import detect

def _row(ts, src, dst, port):
    return {"timestamp": ts, "src_ip": src, "dst_ip": dst, "dst_port": port}

def test_no_alert_below_threshold():
    rows = [_row(f"2026-11-29T10:00:0{i}", "1.1.1.1", "d", i) for i in range(1, 10)]
    cfg = {"threshold_N": 10, "window_T": 10, "cooldown_C": 60, "group_by": "src_ip"}
    assert list(detect(iter(rows), cfg)) == []

def test_alert_at_threshold():
    rows = [_row(f"2026-11-29T10:00:0{i}", "1.1.1.1", "d", i) for i in range(1, 11)]
    cfg = {"threshold_N": 10, "window_T": 10, "cooldown_C": 60, "group_by": "src_ip"}
    alerts = list(detect(iter(rows), cfg))
    assert len(alerts) == 1
    assert alerts[0]["distinct_ports"] == 10

def test_window_expires():
    rows = [_row(f"2026-11-29T10:0{i}:00", "1.1.1.1", "d", i + 1) for i in range(10)]
    cfg = {"threshold_N": 10, "window_T": 10, "cooldown_C": 60, "group_by": "src_ip"}
    assert list(detect(iter(rows), cfg)) == []

def test_cooldown_suppresses_second_alert():
    rows = [_row(f"2026-11-29T10:00:{i:02d}", "1.1.1.1", "d", i + 1) for i in range(10)]
    rows += [_row(f"2026-11-29T10:00:{i:02d}", "1.1.1.1", "d", i + 11) for i in range(30, 40)]
    cfg = {"threshold_N": 10, "window_T": 10, "cooldown_C": 60, "group_by": "src_ip"}
    assert len(list(detect(iter(rows), cfg))) == 1