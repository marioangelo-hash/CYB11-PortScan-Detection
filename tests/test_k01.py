from pathlib import Path
from src.k01_log_reader import parse_line, read_log

def test_parse_line_valid():
    row = {"timestamp": "2026-11-29T10:00:00", "src_ip": "1.2.3.4",
           "dst_ip": "5.6.7.8", "dst_port": "80"}
    assert parse_line(row)["dst_port"] == 80

def test_parse_line_invalid_port():
    assert parse_line({"timestamp": "t", "src_ip": "s",
                       "dst_ip": "d", "dst_port": "abc"}) is None

def test_parse_line_port_out_of_range():
    assert parse_line({"timestamp": "t", "src_ip": "s",
                       "dst_ip": "d", "dst_port": "99999"}) is None

def test_parse_line_missing_field():
    assert parse_line({"timestamp": "t", "src_ip": "s"}) is None

def test_read_log_skips_invalid_and_reports(tmp_path: Path):
    p = tmp_path / "log.csv"
    p.write_text("timestamp,src_ip,dst_ip,dst_port\n2026,t,s,80\n2026,t,s,abc\n",
                 encoding="utf-8")
    errors = []
    records = list(read_log(str(p), error_handler=lambda i, m: errors.append(i)))
    assert len(records) == 1
    assert len(errors) == 1