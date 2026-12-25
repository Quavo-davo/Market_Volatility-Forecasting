import pandas as pd
import numpy as np 
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("TWELVE_DATA_API_KEY")

website = 'https://api.twelvedata.com/time_series'

def get_market_data(symbol,interval):

    params = {
        'symbol': symbol,
        'interval': interval,
        'outputsize': 1000,
        'apikey': API_KEY,
        'timezone': 'UTC',
        'order': 'ASC',
        'start_date': '2020-01-01',
        'end_date': '2024-12-30'
    }

    reponse = requests.get(website, params=params, timeout=30)
    reponse.raise_for_status()

    result = reponse.json()
    print(API_KEY is not None)

    if 'values' not in result:
        raise ValueError(
            f'API error for {symbol}: {result}'
        )

    df = pd.DataFrame(result['values'])

    df['datetime'] = pd.to_datetime(df['datetime'], utc=True)

    price_columns = ['open', 'high', 'low', 'close', 'volume']

    for column in price_columns:
        df[column] = pd.to_numeric(df[column])
        df[column] = pd.to_numeric(df[column]).astype('float64')

    df = df.set_index('datetime').sort_index()

    return df
