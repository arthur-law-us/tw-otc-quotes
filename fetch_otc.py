import urllib.request
import json
import os
from datetime import datetime, timedelta

codes = ["3303", "6104", "5228", "6425"]
prices = {}

if os.path.exists("otc.csv"):
    with open("otc.csv", "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 2 and parts[1] != "0":
                prices[parts[0]] = parts[1]

start_date = (datetime.now() - timedelta(days=10)).strftime("%Y-%m-%d")
domain = "".join(["api", ".", "finmindtrade", ".", "com"])
path = f"/api/v4/data?dataset=TaiwanStockPrice&start_date={start_date}&data_id="

for c in codes:
    try:
        full_url = "https://" + domain + path + c
        req = urllib.request.Request(full_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as res:
            data = json.loads(res.read().decode("utf-8"))
            if data.get("data"):
                latest = data["data"][-1]
                close_p = str(latest.get("close", "")).strip()
                if close_p and close_p != "0":
                    prices[c] = close_p
    except Exception as e:
        print(f"Error {c}:", e)

with open("otc.csv", "w", encoding="utf-8") as f:
    for c in codes:
        f.write(f"{c},{prices.get(c, '0')}\n")
