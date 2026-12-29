import json
from pathlib import Path
from flask import Flask, jsonify

ALERTS = Path("data/alerts.jsonl")
app = Flask(__name__)

def rows():
    if not ALERTS.is_file():
        return []
    return [json.loads(l) for l in ALERTS.read_text().splitlines() if l.strip()]

@app.get("/")
def index():
    data = rows()
    tr = "".join(
        f"<tr><td>{a['ts_last']}</td><td>{a['src_ip']}</td>"
        f"<td>{a['distinct_ports']}</td><td>{a['window_sec']}s</td>"
        f"<td>{a['rule_id']}</td></tr>" for a in data)
    return ("<html><body style='font-family:sans-serif;background:#0f172a;color:#e2e8f0;padding:24px'>"
            "<h1>TimPortScan - Dashboard Alert</h1>"
            f"<p>Total alert: {len(data)}</p>"
            "<table border=1 cellpadding=8>"
            "<tr><th>Waktu</th><th>Src IP</th><th>Port unik</th><th>Jendela</th><th>Rule</th></tr>"
            + tr + "</table></body></html>")

@app.get("/healthz")
def healthz():
    return jsonify({"status": "ok", "alerts": len(rows())}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)