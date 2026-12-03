"""
Question 1 (first cut): how big is the stablecoin market, and how much of it is USDT + USDC?

Reads the file written by ingest/fetch_defillama.py and makes two charts and a short findings file.
Every number in docs/findings.md is written by this script, never typed by hand.

Input:
    data/raw/defillama/supply_by_chain.csv     one row per stablecoin, chain and day
Output:
    docs/charts/stablecoin_supply.png          total supply of the top stablecoins, last 365 days
    docs/charts/usdt_usdc_share.png            USDT + USDC share of that total, last 365 days
    docs/findings.md                           the headline numbers behind the charts

Run from the project folder, after the ingest script:
    python ingest/fetch_defillama.py
    python analysis/stablecoin_share.py
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")                   # draw to files, no window needed
import matplotlib.pyplot as plt
import pandas as pd

IN_FILE = Path("data/raw/defillama/supply_by_chain.csv")
CHART_DIR = Path("docs/charts")
FINDINGS_FILE = Path("docs/findings.md")
WINDOW_DAYS = 365
LEADERS = ["USDT", "USDC"]


def load_daily_supply():
    """Return a table with one row per day and one column per stablecoin (USD supply, all chains added up)."""
    supply = pd.read_csv(IN_FILE, parse_dates=["date"])
    daily = (
        supply.groupby(["date", "symbol"])["circulating_usd"].sum()   # add up every chain
        .unstack("symbol")                                           # symbols become columns
        .sort_index()
    )
    # Coins are not all updated at the same moment, so stop at the last day every coin has data.
    # Otherwise the final day looks like a crash in supply when it is only missing data.
    last_complete_day = supply.groupby("symbol")["date"].max().min()
    daily = daily.loc[:last_complete_day]
    start = last_complete_day - pd.Timedelta(days=WINDOW_DAYS)
    return daily.loc[start:].fillna(0)


def summarise(daily):
    """Work out the headline numbers from the daily table."""
    total = daily.sum(axis=1)
    leaders = daily[[c for c in LEADERS if c in daily.columns]].sum(axis=1)
    share = leaders / total * 100

    first, last = daily.index[0], daily.index[-1]
    return {
        "total": total,
        "share": share,
        "first_day": first.date(),
        "last_day": last.date(),
        "coins": len(daily.columns),
        "total_start_bn": total.iloc[0] / 1e9,
        "total_end_bn": total.iloc[-1] / 1e9,
        "total_change_pct": (total.iloc[-1] / total.iloc[0] - 1) * 100,
        "share_start": share.iloc[0],
        "share_end": share.iloc[-1],
        "share_min": share.min(),
        "share_min_day": share.idxmin().date(),
        "share_max": share.max(),
        "share_max_day": share.idxmax().date(),
    }


def plot_supply(s):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(s["total"].index, s["total"] / 1e9, color="#2a6fdb", linewidth=2)
    ax.set_title(f"Total supply of the top {s['coins']} USD stablecoins, last {WINDOW_DAYS} days")
    ax.set_ylabel("USD billions")
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "Source: DefiLlama stablecoins API", fontsize=8, color="grey")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "stablecoin_supply.png", dpi=150)
    plt.close(fig)


def plot_share(s):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(s["share"].index, s["share"], color="#1a9e77", linewidth=2)
    ax.set_title(f"USDT + USDC share of top {s['coins']} USD stablecoin supply, last {WINDOW_DAYS} days")
    ax.set_ylabel("Share of supply (%)")
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "Source: DefiLlama stablecoins API", fontsize=8, color="grey")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "usdt_usdc_share.png", dpi=150)
    plt.close(fig)


def write_findings(s):
    text = f"""# Findings: stablecoin supply and USDT + USDC share

Written by `analysis/stablecoin_share.py` from DefiLlama data. Period: {s['first_day']} to {s['last_day']}.

- Total supply of the top {s['coins']} USD stablecoins went from ${s['total_start_bn']:,.1f}bn to ${s['total_end_bn']:,.1f}bn ({s['total_change_pct']:+.1f}%).
- USDT + USDC held {s['share_start']:.1f}% of that supply at the start and {s['share_end']:.1f}% at the end.
- The share ranged from {s['share_min']:.1f}% ({s['share_min_day']}) to {s['share_max']:.1f}% ({s['share_max_day']}).

![Stablecoin supply](charts/stablecoin_supply.png)

![USDT + USDC share](charts/usdt_usdc_share.png)

Caveats: covers only the {s['coins']} largest USD stablecoins at download time, so coins that shrank out of the top list are missing
from earlier days. Supply is summed across chains as DefiLlama reports it; bridged tokens can be counted on more than one chain.
"""
    FINDINGS_FILE.write_text(text)


def main():
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    daily = load_daily_supply()
    s = summarise(daily)
    plot_supply(s)
    plot_share(s)
    write_findings(s)
    print(f"Period: {s['first_day']} to {s['last_day']}, {s['coins']} stablecoins")
    print(f"Total supply: ${s['total_start_bn']:,.1f}bn -> ${s['total_end_bn']:,.1f}bn ({s['total_change_pct']:+.1f}%)")
    print(f"USDT + USDC share: {s['share_start']:.1f}% -> {s['share_end']:.1f}%")
    print(f"Saved charts to {CHART_DIR}/ and findings to {FINDINGS_FILE}")


if __name__ == "__main__":
    main()
