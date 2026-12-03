# Findings: stablecoin supply and USDT + USDC share

Written by `analysis/stablecoin_share.py` from DefiLlama data. Period: 2025-12-03 to 2026-12-03.

- Total supply of the top 10 USD stablecoins went from $288.3bn to $266.1bn (-7.7%).
- USDT + USDC held 90.9% of that supply at the start and 90.9% at the end.
- The share ranged from 89.2% (2026-04-03) to 91.2% (2026-12-01).

![Stablecoin supply](charts/stablecoin_supply.png)

![USDT + USDC share](charts/usdt_usdc_share.png)

Caveats: covers only the 10 largest USD stablecoins at download time, so coins that shrank out of the top list are missing
from earlier days. Supply is summed across chains as DefiLlama reports it; bridged tokens can be counted on more than one chain.
