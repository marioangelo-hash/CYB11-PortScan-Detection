"""K-02 Detection Engine. Sliding window T detik, ambang N port, cooldown C."""
from collections import defaultdict
from typing import Dict, List, Iterator

def detect(records: Iterator[Dict], cfg: Dict) -> Iterator[Dict]:
    N = int(cfg.get("threshold_N", 10))
    T = int(cfg.get("window_T", 10))
    C = int(cfg.get("cooldown_C", 60))
    group_by = cfg.get("group_by", "src_ip")

    groups: Dict[str, List[Dict]] = defaultdict(list)
    for r in records:
        groups[r[group_by]].append(r)

    cooldown_until: Dict[str, float] = {}
    for key, items in groups.items():
        sorted_items = sorted(items, key=lambda x: x["timestamp"])
        ports = set()
        ts_first = None
        for item in sorted_items:
            ts = _parse_ts(item["timestamp"])
            if ts_first is None:
                ts_first = ts
            if ts - ts_first > T:
                ports.clear()
                ts_first = ts
            ports.add(item["dst_port"])
            if len(ports) >= N:
                if key in cooldown_until and ts < cooldown_until[key]:
                    break
                cooldown_until[key] = ts + C
                yield {
                    "src_ip": key,
                    "distinct_ports": len(ports),
                    "window_sec": T,
                    "ts_first": sorted_items[0]["timestamp"],
                    "ts_last": item["timestamp"],
                }
                break

def _parse_ts(ts: str) -> float:
    import datetime as _dt
    try:
        return _dt.datetime.fromisoformat(ts).timestamp()
    except ValueError:
        return 0.0