import csv, datetime as dt
from pathlib import Path

now = dt.datetime.now()
rows = []
# Penyerang: 25 port unik dalam 5 detik -> memicu rule (>=10 port unik / 10 detik)
for i, port in enumerate(range(20, 45)):
    rows.append([(now+dt.timedelta(seconds=i*0.2)).isoformat(), "10.10.10.55", "10.10.10.10", port])
# Normal: port berulang -> tidak memicu alert
for i in range(12):
    rows.append([(now+dt.timedelta(seconds=i*0.5)).isoformat(), "10.10.10.20", "10.10.10.10", [80,443,53][i%3]])
rows.sort(key=lambda r: r[0])

Path("data").mkdir(exist_ok=True)
with open("data/sample_traffic.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["timestamp","src_ip","dst_ip","dst_port"]); w.writerows(rows)
print(len(rows),"record -> data/sample_traffic.csv")