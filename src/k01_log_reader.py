"""K-01 Log Reader & Validator."""
import csv
from typing import Iterator, Dict, Callable, Optional

REQUIRED_FIELDS = ("timestamp", "src_ip", "dst_ip", "dst_port")

def parse_line(row: Dict[str, str]) -> Optional[Dict]:
    if not all(f in row and row[f] for f in REQUIRED_FIELDS):
        return None
    try:
        port = int(row["dst_port"])
    except (ValueError, TypeError):
        return None
    if not (0 <= port <= 65535):
        return None
    return {
        "timestamp": row["timestamp"],
        "src_ip": row["src_ip"],
        "dst_ip": row["dst_ip"],
        "dst_port": port,
    }

def read_log(path: str, error_handler: Optional[Callable[[int, str], None]] = None) -> Iterator[Dict]:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=2):
            parsed = parse_line(row)
            if parsed is None:
                if error_handler:
                    error_handler(i, f"baris invalid: {row}")
                continue
            yield parsed