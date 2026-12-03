# Stablecoin Market Analytics

A data pipeline and analysis of the stablecoin market: how much supply there is, which coins and chains hold it,
and when stablecoins drift from their $1 peg. Built with Python, SQL (DuckDB), Power BI, Excel and Dune,
using only free, public data.

**Status:** in progress. Ingestion and the first analysis (supply and USDT + USDC share) work today.
The SQL models, anomaly detection and dashboards are being added week by week (see the roadmap below).

## First results

Total supply of the largest USD stablecoins over the last 365 days, and the share held by the two leaders, USDT and USDC.
The numbers behind these charts are in [docs/findings.md](docs/findings.md), written by the analysis script, not typed by hand.

![Stablecoin supply](docs/charts/stablecoin_supply.png)

![USDT + USDC share](docs/charts/usdt_usdc_share.png)

## Questions this project answers
1. How has total stablecoin supply changed over 2 years, and on which chains is it growing fastest?
2. Does a jump in stablecoin supply come before rises in BTC trading volume?
3. When did USDC or USDT move more than 0.5% from $1, and what happened to volume?
4. Which days had unusual volume or price moves (flagged automatically)?
5. What would a compliance analyst want on a daily monitoring screen?

## Method
1. **Ingest** (`ingest/fetch_defillama.py`): download the 10 largest USD-pegged stablecoins and their daily
   circulating supply on every chain from the DefiLlama stablecoins API. Retries on failure and saves to `data/raw/`.
2. **Analyse** (`analysis/stablecoin_share.py`): add up supply across chains for each coin and day, stop at the last day
   every coin has data (so a late update does not look like a crash), then chart total supply and the USDT + USDC share
   for the last 365 days and write the headline numbers to `docs/findings.md`.
3. **Next:** load into DuckDB, build a star schema with window-function marts and data-quality checks, flag anomalies
   (z-score, then Isolation Forest), and report in Power BI and Excel.

**Caveats:** the coin list is today's top 10, so coins that were large earlier but have since shrunk are left out of earlier days.
Bridged tokens can be counted on more than one chain.

## Data sources (all free and public, no API keys)
- [DefiLlama stablecoins API](https://api-docs.defillama.com/): daily circulating supply per stablecoin and chain
- [Binance public data](https://github.com/binance/binance-public-data/): daily klines for BTCUSDT, ETHUSDT, USDCUSDT (planned)
- [Dune](https://dune.com): on-chain transfers and exchange wallet flows (planned)

## Run it yourself
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env

python ingest/fetch_defillama.py       # download data to data/raw/defillama/
python analysis/stablecoin_share.py    # make the charts and docs/findings.md
```

## Project layout
```
ingest/     Python scripts that download data
analysis/   Python analysis scripts that write charts and findings
sql/        staging/, marts/ (star schema), checks/ (data-quality tests)   [planned]
notebooks/  analysis and anomaly detection                                [planned]
powerbi/    dashboard file and screenshots                                [planned]
excel/      monthly summary workbook                                      [planned]
docs/       charts, findings and architecture
data/raw/   downloaded files (not committed)
```

## Roadmap
- [x] Repo setup and DefiLlama ingestion
- [x] Supply and USDT + USDC share analysis with charts
- [ ] Binance daily klines ingestion
- [ ] DuckDB load, star schema and data-quality checks
- [ ] Peg-deviation and anomaly detection notebook
- [ ] Dune dashboard, Power BI dashboard and Excel workbook

## Author
Prashant Thapa, Master of Data Science, Deakin University. Feedback welcome via GitHub issues.
