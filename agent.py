
from optimization import optimize_cash_reserve


def run_cash_management_agent(forecast, available_cash):

    # Analyze forecast and optimize cash reserve
    result = optimize_cash_reserve(forecast, available_cash)

    recommendations = []

    if result["additional_cash_needed"] > 0:
        recommendations.append(
            "WARNING: Additional cash is required. "
            "Arrange funds before the forecast period."
        )
    else:
        recommendations.append(
            "Available cash is sufficient for the forecast period."
        )

    if result["excess_cash"] > 0:
        recommendations.append(
            "Review excess cash to avoid keeping unnecessary reserves."
        )

    if result["total_forecast_demand"] > 0:
        recommendations.append(
            "Monitor daily cash demand and update forecasts regularly."
        )

    return {
        "analysis": result,
        "recommendations": recommendations,
        "agent_status": "Analysis completed"
    }
