# Stablecoin Market Analytics

Daily pipeline and dashboards on stablecoin supply and crypto exchange market data, built with Python, SQL (DuckDB), Power BI, Excel and Dune.

Status: in progress (week 1: repo setup and ingestion).

## Questions this project answers
1. How has total stablecoin supply changed over 2 years, and on which chains is it growing fastest?
2. Does a jump in stablecoin supply come before rises in BTC trading volume?
3. When did USDC or USDT move more than 0.5% from $1, and what happened to volume?
4. Which days had unusual volume or price moves (flagged automatically)?
5. What would a compliance analyst want on a daily monitoring screen?

## Data sources (all free and public)
- [DefiLlama stablecoins API](https://api-docs.defillama.com/): daily circulating supply per stablecoin and chain
- [Binance public data](https://github.com/binance/binance-public-data/): daily klines for BTCUSDT, ETHUSDT, USDCUSDT
- [Dune](https://dune.com): on-chain transfers and exchange wallet flows (query links added in week 3)

## Project layout
```
ingest/     Python scripts that download and load data
sql/        staging/, marts/ (star schema), checks/ (data-quality tests)
notebooks/  analysis and anomaly detection
powerbi/    dashboard file and screenshots
excel/      monthly summary workbook
docs/       architecture diagram and findings
data/raw/   downloaded files (not committed)
```

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Findings
Added in week 4. Every number here will come from the analysis output.
