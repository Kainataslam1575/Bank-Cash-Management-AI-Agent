
import pandas as pd


def optimize_cash_reserve(forecast, available_cash,
                          safety_buffer=0.15):

    daily_demand = forecast["predicted_cash_demand"]

    total_forecast = float(daily_demand.sum())

    recommended_reserve = total_forecast * (1 + safety_buffer)

    shortage = max(0, recommended_reserve - available_cash)

    excess = max(0, available_cash - recommended_reserve)

    return {
        "total_forecast_demand": round(total_forecast, 2),
        "recommended_cash_reserve": round(recommended_reserve, 2),
        "available_cash": round(available_cash, 2),
        "additional_cash_needed": round(shortage, 2),
        "excess_cash": round(excess, 2),
        "safety_buffer_percent": safety_buffer * 100
    }
