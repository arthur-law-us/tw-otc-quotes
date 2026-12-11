import urllib.request
import json
import os

codes = ["3303", "6104", "5228", "6425"]
prices = {}

if os.path.exists("otc.csv"):
    with open("otc.csv", "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 2:
                prices[parts[0]] = parts[1]

url = "https://tpex.org.tw"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

try:
    with urllib.request.urlopen(req, timeout=20) as res:
        data = json.loads(res.read().decode("utf-8"))
        for item in data:
            c = str(item.get("SecuritiesCompanyCode", "")).strip()
            if c in codes:
                close_p = str(item.get("Close", "")).strip()
                if close_p and close_p != "---":
                    prices[c] = close_p
except Exception as e:
    print("Fetch error:", e)

with open("otc.csv", "w", encoding="utf-8") as f:
    for c in codes:
        f.write(f"{c},{prices.get(c, '0')}\n")
