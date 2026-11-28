# Before GTA 6: How India and the US Changed (2013-2024)

GTA 5 launched in 2013 and GTA 6 in 2026. This project looks at what changed in between,
using World Bank data up to 2024.

## Key findings
1. **Price:** GTA 5's $59.99 equals $80.78 in 2024 dollars (US inflation), so GTA 6's $79.99 is $0.79 lower.
2. **Internet:** India's internet users rose from 12.3% to 64.9% of the population (+52.6 points). The US rose from 71.4% to 94.7% (+23.3 points).
3. **Prices overall:** the consumer price index rose 73.5% in India and 34.7% in the US.

## Tools
Python (requests, pandas), SQLite, Power BI

## Process
1. Collected data from the World Bank API with Python.
2. Stored it in SQLite and used SQL to compare years and join tables.
3. Exported `gta6_final.csv` (2 countries, 2013-2024, 6 metrics).
4. Built a 3-page Power BI dashboard with DAX measures.

## Dashboard
### Overview
![Overview](overview.png)

### Technology and economy
![Technology and economy](tech_economy.png)

### Population and CO2
![Population and CO2](population_co2.png)

## Files
- `step10.py`: collects all six metrics
- `gta6_final.csv`: final dataset
- `gta6_dashboard.pbix`: Power BI dashboard

## Limitations
- The comparison ends in 2024. US CPI for 2025 was missing in the data pulled.
- The game price compares US standard edition launch prices only.
- GDP per person is in current US$, not adjusted for inflation.
- The charts show what changed, not why.

*Fan-made data project. Not affiliated with or endorsed by Rockstar Games. Data: World Bank.*
