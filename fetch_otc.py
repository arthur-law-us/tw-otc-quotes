import urllib.request
import json
import os
from datetime import datetime, timedelta

codes = ["6548", "6425"]
rows = {}

if os.path.exists("otc.csv"):
    with open("otc.csv", "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 6 and parts[1] != "0":
                rows[parts[0]] = line.strip()

start_date = (datetime.now() - timedelta(days=180)).strftime("%Y-%m-%d")
domain = "".join(["api", ".", "finmindtrade", ".", "com"])
path = f"/api/v4/data?dataset=TaiwanStockPrice&start_date={start_date}&data_id="

for c in codes:
    try:
        req = urllib.request.Request("https://" + domain + path + c, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as res:
            data = json.loads(res.read().decode("utf-8"))
            closes = [float(x["close"]) for x in data.get("data", []) if x.get("close")]
            if len(closes) >= 2:
                e12 = e26 = closes[0]
                macd = 0.0
                for p in closes:
                    e12 = p * (2 / 13) + e12 * (11 / 13)
                    e26 = p * (2 / 27) + e26 * (25 / 27)
                    dif = e12 - e26
                    macd = dif * (2 / 10) + macd * (8 / 10)
                rows[c] = f"{c},{closes[-1]:.2f},{closes[-2]:.2f},{e12:.4f},{e26:.4f},{macd:.4f}"
    except Exception as e:
        print(f"Error {c}:", e)

with open("otc.csv", "w", encoding="utf-8") as f:
    for c in codes:
        f.write(rows.get(c, f"{c},0,0,0,0,0") + "\n")
