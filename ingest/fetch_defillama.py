"""
Download daily stablecoin circulating supply, per stablecoin and per chain, from DefiLlama.

Source: DefiLlama stablecoins API (free, no key). Docs: https://api-docs.defillama.com/
Output (overwritten on every run, because the API always returns the full history):
    data/raw/defillama/stablecoins.csv        one row per stablecoin we track
    data/raw/defillama/supply_by_chain.csv    one row per stablecoin, chain and day

Run from the project folder:
    python ingest/fetch_defillama.py
"""

import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

BASE_URL = "https://stablecoins.llama.fi"
TOP_N = 10                      # how many of the largest USD stablecoins to track
OUT_DIR = Path("data/raw/defillama")


def get_json(url, attempts=3):
    """GET a URL and return the parsed JSON. Retry a few times, because public APIs sometimes fail briefly."""
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(url, timeout=60)
            response.raise_for_status()          # turns HTTP errors (404, 500...) into exceptions
            return response.json()
        except requests.RequestException as error:
            print(f"  attempt {attempt} failed: {error}")
            if attempt == attempts:
                raise                            # give up and stop the script
            time.sleep(5 * attempt)              # wait 5s, then 10s, before trying again


def fetch_top_stablecoins(n):
    """Return the n largest USD-pegged stablecoins (by current circulating supply) as a DataFrame."""
    data = get_json(f"{BASE_URL}/stablecoins")
    rows = []
    for asset in data["peggedAssets"]:
        if asset["pegType"] != "peggedUSD":      # skip EUR, gold etc. so all amounts are in USD
            continue
        rows.append({
            "stablecoin_id": asset["id"],
            "name": asset["name"],
            "symbol": asset["symbol"],
            "peg_mechanism": asset.get("pegMechanism"),   # fiat-backed, crypto-backed, algorithmic
            "circulating_usd_now": asset["circulating"].get("peggedUSD", 0),
        })
    coins = pd.DataFrame(rows)
    return coins.sort_values("circulating_usd_now", ascending=False).head(n)


def fetch_supply_history(stablecoin_id, symbol):
    """Return daily circulating supply for one stablecoin on every chain, as a DataFrame (long format)."""
    data = get_json(f"{BASE_URL}/stablecoin/{stablecoin_id}")
    rows = []
    # chainBalances looks like: {"Ethereum": {"tokens": [{"date": 1700000000, "circulating": {"peggedUSD": 123.4}}, ...]}, ...}
    for chain, chain_data in data["chainBalances"].items():
        for point in chain_data["tokens"]:
            rows.append({
                "date": datetime.fromtimestamp(point["date"], tz=timezone.utc).date(),  # unix seconds -> date
                "stablecoin_id": stablecoin_id,
                "symbol": symbol,
                "chain": chain,
                "circulating_usd": point.get("circulating", {}).get("peggedUSD"),
            })
    return pd.DataFrame(rows)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fetched_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    print(f"Fetching the top {TOP_N} USD stablecoins...")
    coins = fetch_top_stablecoins(TOP_N)
    coins["fetched_at"] = fetched_at
    coins.to_csv(OUT_DIR / "stablecoins.csv", index=False)
    print(coins[["symbol", "name", "circulating_usd_now"]].to_string(index=False))

    histories = []
    for coin in coins.itertuples():
        print(f"Fetching supply history for {coin.symbol}...")
        histories.append(fetch_supply_history(coin.stablecoin_id, coin.symbol))
        time.sleep(1)                            # be polite to a free API

    supply = pd.concat(histories, ignore_index=True)
    supply["fetched_at"] = fetched_at
    supply.to_csv(OUT_DIR / "supply_by_chain.csv", index=False)

    # Short summary so you can sanity-check the run in the terminal
    print(f"\nSaved {len(supply):,} rows to {OUT_DIR / 'supply_by_chain.csv'}")
    print(f"Dates: {supply['date'].min()} to {supply['date'].max()}")
    print(f"Stablecoins: {supply['symbol'].nunique()}, chains: {supply['chain'].nunique()}")


if __name__ == "__main__":
    main()
