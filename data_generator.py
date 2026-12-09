
import pandas as pd
import numpy as np


def generate_bank_data(days=365):
    np.random.seed(42)

    dates = pd.date_range(
        end=pd.Timestamp.today().normalize(),
        periods=days,
        freq="D"
    )

    records = []

    for date in dates:
        weekday = date.weekday()

        # Simulated daily cash withdrawals
        base_demand = 5_000_000

        weekday_effect = 1.25 if weekday == 4 else 1.0
        month_end_effect = 1.20 if date.day >= 25 else 1.0

        withdrawals = (
            base_demand
            * weekday_effect
            * month_end_effect
            * np.random.uniform(0.75, 1.25)
        )

        deposits = withdrawals * np.random.uniform(0.65, 1.15)

        records.append({
            "date": date.strftime("%Y-%m-%d"),
            "cash_withdrawals": round(withdrawals, 2),
            "cash_deposits": round(deposits, 2),
            "net_cash_demand": round(withdrawals - deposits, 2),
            "data_type": "SIMULATED"
        })

    return pd.DataFrame(records)


if __name__ == "__main__":
    df = generate_bank_data()
    df.to_csv("bank_cash_data.csv", index=False)
    print("Simulated banking dataset created successfully.")
    print(df.head())
