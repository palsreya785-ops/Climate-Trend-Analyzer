import pandas as pd
import numpy as np

def generate_data():
    dates = pd.date_range(start="1900-01-01", end="2023-12-31", freq='ME')

    np.random.seed(42)

    temp = 8 + np.sin(np.linspace(0, 50, len(dates))) # seasonality
    trend = np.linspace(0, 1.5, len(dates)) # warming trend
    noise = np.random.normal(0, 0.3, len(dates)) # randomness

    temperature = temp + trend + noise

    # add anomalies
    anomaly_indices = np.random.choice(len(dates), 20)
    temperature[anomaly_indices] += np.random.uniform(2, 4, 20)

    df = pd.DataFrame({
        "Date": dates,
        "Temperature": temperature
    })

    df.to_csv("data/raw/climate.csv", index=False)

if __name__ == "__main__":
    generate_data()
