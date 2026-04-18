def detect_anomalies(df):
    mean = df['Temperature'].mean()
    std = df['Temperature'].std()

    df['Anomaly'] = df['Temperature'].apply(
        lambda x: x if abs(x - mean) > 2 * std else None
    )
    return df
