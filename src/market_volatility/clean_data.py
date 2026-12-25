import pandas as pd 
import numpy as np
from .extract import get_market_data

def cleaned():
    ds = get_market_data('SPY', '1day')

    ds['Ratio'] = ds['close'] / ds['close'].shift(1)
    ds['Log_Return'] = np.log(ds['Ratio'])
    ds['Returns'] = ds['close'].pct_change()
    ds['Year_vol'] = ds['Returns'].rolling(window=252).std()
    ds['Week_vol'] = ds['Returns'].rolling(window=7).std()
    ds['Moth_vol'] = ds['Returns'].rolling(window=30).std()

    # print(ds[['Year_vol','Week_vol', 'Moth_vol']])
    return ds
