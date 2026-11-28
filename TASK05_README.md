# Task 05: Time-Series Forecasting with ARIMA and Prophet

## Project Overview
This project focuses on analyzing daily demand data and forecasting future demand using time-series forecasting techniques.

## Dataset
- Dataset: Daily Demand Time Series
- Observations: 30
- Frequency: Daily
- Target Variable: Demand
- Additional Features: Marketing Event and Holiday

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Statsmodels
- Scikit-learn
- Prophet
- Jupyter Notebook

## Analysis Performed

1. Dataset loading and exploration.
2. Missing value and duplicate checking.
3. Daily demand visualization.
4. Time-series decomposition.
5. Augmented Dickey-Fuller (ADF) stationarity test.
6. First-order differencing.
7. ARIMA model development.
8. Prophet model development.
9. Model evaluation using MAPE and RMSE.
10. Thirty-day future demand forecasting.

## Model Performance

| Model | MAPE (%) | RMSE |
|---|---:|---:|
| ARIMA | 6.39 | 14.62 |
| Prophet | 1.03 | 2.05 |

Prophet performed better than ARIMA on the six-observation test set.

## Project Structure

```text
RabTech Task2/
│
├── data/
│   └── raw/
│       └── daily-demand-series.csv
│
├── notebooks/
│   └── task05_time_series_forecasting.ipynb
│
├── TASK05_README.md
└── requirements.txt
```

## Conclusion

Both ARIMA and Prophet models were developed to forecast daily demand. Prophet achieved lower MAPE and RMSE on the test dataset.

Thirty-day future forecasts were generated using both models.

**Limitation:** The dataset contains only 30 observations. Therefore, the forecasts are exploratory and should not be treated as reliable long-term predictions.

## How to Run

1. Clone or download the repository.
2. Install the required dependencies.
3. Open the notebook using Jupyter Notebook.
4. Run all cells sequentially.