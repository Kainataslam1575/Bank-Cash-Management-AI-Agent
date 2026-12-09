
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor


def forecast_cash_demand(data, days=7):
    df = data.copy()

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    target = "cash_withdrawals"

    df["day_of_week"] = df["date"].dt.dayofweek
    df["day"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["lag_1"] = df[target].shift(1)
    df["lag_7"] = df[target].shift(7)
    df["rolling_7"] = df[target].shift(1).rolling(7).mean()

    features = [
        "day_of_week", "day", "month",
        "lag_1", "lag_7", "rolling_7"
    ]

    training = df.dropna().copy()

    if len(training) < 30:
        raise ValueError("At least 38 days of data are required.")

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(training[features], training[target])

    history = df[target].tolist()
    last_date = df["date"].max()

    results = []

    for i in range(1, days + 1):
        next_date = last_date + pd.Timedelta(days=i)

        row = pd.DataFrame([{
            "day_of_week": next_date.dayofweek,
            "day": next_date.day,
            "month": next_date.month,
            "lag_1": history[-1],
            "lag_7": history[-7],
            "rolling_7": np.mean(history[-7:])
        }])

        prediction = float(model.predict(row[features])[0])
        prediction = max(0, prediction)

        results.append({
            "date": next_date.strftime("%Y-%m-%d"),
            "predicted_cash_demand": round(prediction, 2)
        })

        history.append(prediction)

    return pd.DataFrame(results)
