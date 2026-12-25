# Market_Volatility-Forecasting

A project that forecasts Weekly volatility for SPY using Lasso Regression, and compares the results against ARIMA, Naive Baseline.

## What it does

- **Data:** loads SPY from Twelve Data for 2020-2025.
- **Features:** turns prices into returns and builds log returns, volume etc.
- **Model:** fits Lasso Regression on the training period.
- **Evaluate:** compares forecasts with realised volatility on data the model has not seen.

```
[source]  ->  returns + features  ->  model  ->  forecast  ->  evaluation
```
How to run

You need uv. The project requires Python 3.14 or newer.

bash
git clone [repo-url]
cd [repo-folder]
uv sync
uv run market-volatility
Data source

Tech stack
Python 3.14+, managed with uv
pandas, NumPy and SciPy for data and maths
statsmodels and scikit-learn for modelling
MLflow for experiment tracking
Matplotlib and seaborn for plots
requests for HTTP calls

## Target and features

| Column | Description |
|---|---|
| `Week_Vol` | Weekly Volatility the target|

## Results

| Model | MSE | RMSE |
|---|---|---|
| ARIMA| 0.000031 | 0.005584|
| Naive Baseline| 0.000032| 0.005614|
| [Model] | 0.000015 |  0.0039|

## Design decisions
Lasso regression. Due to Lasso removing bad features completely, I would 100% find one that will hold me back, so I would let the model do it for me rather than me find it myself.
Time-ordered split. Training: before 2023. Test: 2023 onwards. 
MSE, RMSE. Due to it being to most simplest to use

## Limitations

Due to not being experience my baselines plot were flat and I couldn't find any solutions on how to fix it, and my compute power is strong enough to go deeper in the parameters either for my main model

## Credits

Data: Twelve Data API.
