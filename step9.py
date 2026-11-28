import sqlite3
import requests
import pandas as pd

indicators = {
    "cpi": "FP.CPI.TOTL",
    "internet_pct": "IT.NET.USER.ZS",
    "mobile_per_100": "IT.CEL.SETS.P2",
    "population": "SP.POP.TOTL",
    "gdp_per_capita": "NY.GDP.PCAP.CD",
    "co2_per_capita": "EN.GHG.CO2.PC.CE.AR5",
}

rows = []
for metric, code in indicators.items():
    url = f"https://api.worldbank.org/v2/country/IND;USA/indicator/{code}"
    params = {"date": "2013:2024", "format": "json", "per_page": 100}
    data = requests.get(url, params=params, timeout=60).json()

    for row in data[1]:
        rows.append({
            "country": row["country"]["value"],
            "year": int(row["date"]),
            "metric": metric,
            "value": row["value"],
        })

df = pd.DataFrame(rows)
final = df.pivot(index=["country", "year"], columns="metric", values="value").reset_index()

conn = sqlite3.connect("gta6_world.db")
final.to_sql("world", conn, if_exists="replace", index=False)
conn.close()

final.to_csv("gta6_final.csv", index=False)
print(final.shape)
print(final.isna().sum())