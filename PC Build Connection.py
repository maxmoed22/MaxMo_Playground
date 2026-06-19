import pandas as pd
import ssl

# Create SSL context that uses certifi certificates
ssl_context = ssl.create_default_context(cafile='/Users/maxmoed/MaxMo_Playground/venv/lib/python3.13/site-packages/certifi/cacert.pem')

sheet_id = "1Ku71mNl620_QyO0U8P6flsZW5WpVvKcMHLE-clsn_bY"

url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

# Use requests to handle SSL properly
import requests
from io import StringIO

response = requests.get(url, verify='/Users/maxmoed/MaxMo_Playground/venv/lib/python3.13/site-packages/certifi/cacert.pem')
df = pd.read_csv(StringIO(response.text), skiprows=2, header=0)

print(df)

df.to_csv("tests/pcbuild.csv", index=False)
