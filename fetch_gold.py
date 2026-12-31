import akshare as ak
import pandas as pd
import json
import math
from datetime import datetime, timedelta, timezone

now = datetime.now(timezone(timedelta(hours=8)))

data = ak.spot_hist_sge(symbol="Au99.99")
data["date"] = pd.to_datetime(data["date"])
data["close"] = pd.to_numeric(data["close"], errors="coerce")
data = data.dropna(subset=["date", "close"])
data = data[data["close"].map(lambda x: math.isfinite(x) and x > 0)]
data = data.sort_values("date")

if data.empty:
    raise RuntimeError("没有获取到有效黄金行情")

history = data.tail(366).copy()
history["date"] = history["date"].dt.strftime("%Y-%m-%d")

latest = history.iloc[-1]

result = {
    "symbol": "Au99.99",
    "price": float(latest["close"]),
    "date": latest["date"],
    "price_type": "daily_close",
    "unit": "CNY/g",
    "source": "SGE / AKShare",
    "updated_at": now.isoformat(),
    "history": history[["date", "close"]].to_dict("records")
}

with open("gold.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2, allow_nan=False)

print("黄金行情采集成功")
print(result["price"], result["date"])
