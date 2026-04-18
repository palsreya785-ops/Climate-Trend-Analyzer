def add_features(df):
    df['RollingAvg'] = df['Temperature'].rolling(window=12).mean()
    return df