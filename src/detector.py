import json, os, time
from pathlib import Path
from src.k01_log_reader import read_log
from src.k02_detection_engine import detect
from src.k03_config_manager import get_config_or_default
from src.k04_detection_store import DetectionStore
from src.k05_error_logger import get_logger, log_invalid_line

cfg = get_config_or_default("config/config.json")
print("config:", cfg, flush=True)

logger = get_logger("data/error.log")
records = list(read_log(cfg["log_path"], lambda i, m: log_invalid_line(i, m, logger)))
alerts = list(detect(iter(records), cfg))

store = DetectionStore(cfg.get("storage_path", "data/detection_store.db"))
Path("data").mkdir(exist_ok=True)
with open("data/alerts.jsonl", "w", encoding="utf-8") as fh:
    for a in alerts:
        a["rule_id"] = "port_scan_threshold"
        store.insert(a)
        fh.write(json.dumps(a) + "\n")
        print("ALERT", a["rule_id"], "src=", a["src_ip"],
              "ports=", a["distinct_ports"], "/", a["window_sec"], "s", flush=True)
store.close()
print("selesai:", len(records), "record,", len(alerts), "alert -> data/alerts.jsonl", flush=True)

# Modul 7: tetap hidup di dalam container agar status "Up" & healthcheck OK
if os.environ.get("M7_KEEPALIVE") == "1":
    hb = Path("data/.heartbeat")
    while True:
        hb.write_text(str(time.time()))
        time.sleep(5)