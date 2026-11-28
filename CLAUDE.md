# Stablecoin Market Analytics (portfolio project)

Owner: Prashant Thapa. Public portfolio project for data analyst, fintech and crypto/AML job applications.
Full plan: "Stablecoin Market Analytics Project" doc (claude.ai). This file is the brief for Claude Code.

## Goal
A daily pipeline that collects stablecoin supply and exchange market data, models it in SQL, flags unusual moves,
and reports it in Power BI, Excel and a Python notebook. It must prove: SQL, Python, Power BI, Excel, (optional) Databricks, on-chain analysis (Dune).

## Rules for Claude Code in this repo
- Prashant must be able to explain every line in an interview. Explain each step as you build it, keep code simple and commented, and stop for him to run things himself.
- Only free, public data. No API keys or secrets committed (use a .env file, listed in .gitignore).
- Every number in README/findings must come from the analysis output, never typed by hand.
- Python 3.11+, pandas, requests, duckdb. Plain SQL files in sql/ (DuckDB dialect, portable to PostgreSQL).

## Data sources
- DefiLlama stablecoins API (https://api-docs.defillama.com/): daily circulating supply per stablecoin and chain.
- Binance public data (https://github.com/binance/binance-public-data/, data.binance.vision): daily klines for BTCUSDT, ETHUSDT, USDCUSDT.
- Binance public market-data API: latest prices.
- Dune (dune.com): on-chain stablecoin transfers and exchange wallet flows (queries written in Dune; links in README).

## Layout
- ingest/   Python scripts: fetch_defillama.py, fetch_binance.py, load_duckdb.py
- sql/      staging/, marts/ (fact_daily_market, fact_stablecoin_supply, dim_date, dim_asset, dim_chain), checks/
- notebooks/ analysis.ipynb (questions 1-3, anomaly flags: z-score then Isolation Forest)
- powerbi/  .pbix + screenshots (3 pages: market overview, supply by chain, alerts)
- excel/    monthly summary workbook (Power Query + pivot)
- docs/     architecture image, findings, video link
- data/raw/ downloaded files (gitignored)

## Questions the project answers
1. How has total stablecoin supply changed over 2 years, and on which chains is it growing fastest?
2. Does a jump in stablecoin supply come before rises in BTC trading volume?
3. When did USDC or USDT move more than 0.5% from $1, and what happened to volume?
4. Which days had unusual volume or price moves (flagged automatically)?
5. What would a compliance analyst want on a daily monitoring screen?

## Build order (4 weeks, about 1 hour a day)
1. Week 1: repo setup, ingestion scripts, cleaning, daily schedule.
2. Week 2: DuckDB load, star schema, window-function marts, data-quality checks (optional Databricks Free Edition run).
3. Week 3: notebook findings + anomaly detection; Dune dashboard.
4. Week 4: Power BI dashboard, Excel workbook, README with findings and screenshots, 2-minute video.

Start with week 1, step 1.
