"""K-03 Config Manager."""
import json
from pathlib import Path
from typing import Dict

DEFAULT_CONFIG: Dict = {
    "threshold_N": 10,
    "window_T": 10,
    "cooldown_C": 60,
    "group_by": "src_ip",
    "log_path": "data/sample_traffic.csv",
}

def load_config(path: str = "config/config.json") -> Dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_config(cfg: Dict, path: str = "config/config.json") -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)

def get_config_or_default(path: str = "config/config.json") -> Dict:
    p = Path(path)
    if not p.exists():
        return dict(DEFAULT_CONFIG)
    return load_config(path)