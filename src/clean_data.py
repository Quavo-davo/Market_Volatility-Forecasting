import pandas as pd 
import numpy as np
from extract import get_market_data

df = get_market_data('SPY', '1day')

df['Ratio'] = df['close'] / df['close'].shift(1)
df['Log_Return'] = np.log(df['Ratio'])
df['Returns'] = df['close'].pct_change()
df['Year_vol'] = df['Returns'].rolling(window=252).std()
df['Week_vol'] = df['Returns'].rolling(window=7).std()
df['Moth_vol'] = df['Returns'].rolling(window=30).std()

print(df[['Year_vol','Week_vol', 'Moth_vol']])

