#!/usr/bin/env python3
"""Refresh the shared launch and market snapshots; never collect visitor data."""
from datetime import datetime, timezone
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
import json, math, sys

OUT = Path(__file__).resolve().parents[1] / "data/dashboard.json"
UTC = timezone.utc

def now():
    return datetime.now(UTC)

def iso():
    return now().isoformat(timespec="seconds").replace("+00:00", "Z")

def fetch(url):
    req = Request(url, headers={"User-Agent": "SaulTheoryDashboard/1.0", "Accept": "application/json"})
    with urlopen(req, timeout=18) as response:
        return json.load(response)

def timestamp(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))

def positive(value):
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise ValueError("Invalid price or exchange rate")
    return number

def launches():
    url = ("https://ll.thespacedevs.com/2.3.0/launches/upcoming/"
           "?limit=10&include_suborbital=false&ordering=net&mode=normal&hide_recent_previous=true&format=json")
    rows = []
    for launch in fetch(url)["results"]:
        status = launch.get("status") or {}
        net = launch.get("net")
        end = launch.get("window_end") or net
        if not net or not end or timestamp(end) <= now() or status.get("id") in {3, 4, 6, 7}:
            continue
        rows.append({
            "name": launch["name"], "net": net,
            "window_start": launch.get("window_start") or net, "window_end": end,
            "precision": (launch.get("net_precision") or {}).get("name", "Unknown"),
            "status": status.get("abbrev", "Unknown"),
            "site": ((launch.get("pad") or {}).get("location") or {}).get("name", ""),
            "url": launch.get("url"),
        })
    if not rows:
        raise ValueError("No upcoming launches with usable windows")
    return {"updated_at": iso(), "items": rows}

def bitcoin():
    item = fetch("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=cny%2Cusd&include_24hr_change=true&include_last_updated_at=true")["bitcoin"]
    return {"cny": positive(item["cny"]), "usd": positive(item["usd"]), "change_24h": item.get("cny_24h_change"),
            "updated_at": datetime.fromtimestamp(item["last_updated_at"], UTC).isoformat(timespec="seconds").replace("+00:00", "Z")}

def silver():
    quote = fetch("https://api.gold-api.com/price/XAG")
    if quote.get("currency") != "USD" or quote.get("symbol") != "XAG":
        raise ValueError("Unexpected silver quote currency or symbol")
    fx = fetch("https://api.frankfurter.dev/v1/latest?base=USD&symbols=CNY")
    usd = positive(quote["price"])
    rate = positive(fx["rates"]["CNY"])
    return {"cny_per_gram": usd * rate / 31.1034768,
            "usd_per_troy_ounce": usd, "usd_cny": rate, "fx_date": fx["date"],
            "updated_at": quote["updatedAt"]}

def gold():
    quote = fetch("https://api.gold-api.com/price/XAU")
    if quote.get("currency") != "USD" or quote.get("symbol") != "XAU":
        raise ValueError("Unexpected gold quote currency or symbol")
    return {"usd_per_troy_ounce": positive(quote["price"]), "updated_at": quote["updatedAt"]}

def main():
    data = json.loads(OUT.read_text()) if OUT.exists() else {}
    jobs = {"launches": launches, "bitcoin": bitcoin, "silver": silver, "gold": gold}
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {name: pool.submit(fn) for name, fn in jobs.items()}
        for name, future in futures.items():
            try:
                data[name] = future.result()
                print(name + ": refreshed")
            except Exception as exc:
                print(f"WARNING: {name}: {type(exc).__name__}; retaining previous snapshot", file=sys.stderr)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

if __name__ == "__main__":
    main()
