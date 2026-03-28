from statsmodels.tsa.arima.model import ARIMA
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import pandas as pd
from src.db import write_table

def run_forecasting(df, config):
    horizon = config["forecast"]["horizon"]

    all_forecasts = []

    last_year = df.index.max()

    for col in df.columns:
        try:
            model = ARIMA(df[col], order=(1,1,1))
            fitted = model.fit()
            forecast = fitted.forecast(steps=horizon)

            for i, val in enumerate(forecast):
                all_forecasts.append({
                    "year": last_year + i + 1,
                    "variable": col,
                    "value": val
                })

        except:
            continue

    forecast_df = pd.DataFrame(all_forecasts)

    write_table(forecast_df, "forecast_outputs")

    return forecast_df


# def run_forecasting(df, config):
#     horizon = config["forecast"]["horizon"]

#     forecasts = {}

#     for col in df.columns:
#         try:
#             model = ARIMA(df[col], order=(1,1,1))
#             fitted = model.fit()
#             forecast = fitted.forecast(steps=horizon)

#             forecasts[col] = forecast
#         except:
#             continue

#     forecast_df = pd.DataFrame(forecasts)
#     forecast_df.to_csv("outputs/forecasts/forecast.csv")

#     return forecast_df