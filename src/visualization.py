import matplotlib.pyplot as plt
import seaborn as sns

# 1. Trend + Anomaly
def plot_trend_anomaly(df):
    plt.figure(figsize=(12,6))
    plt.plot(df['Date'], df['Temperature'], label='Temp')
    plt.plot(df['Date'], df['RollingAvg'], label='Rolling Avg')

    anomalies = df[df['Anomaly'].notna()]
    plt.scatter(anomalies['Date'], anomalies['Temperature'], label='Anomalies')

    plt.legend()
    plt.title("Temperature Trend with Anomalies")
    plt.savefig("outputs/graphs/trend_anomaly.png")
    plt.close()


# 2. Heatmap
def plot_heatmap(df):
    pivot = df.pivot_table(values='Temperature', index='Month', columns='Year')

    plt.figure(figsize=(14,6))
    sns.heatmap(pivot)
    plt.title("Monthly Heatmap")

    plt.savefig("outputs/graphs/heatmap.png")
    plt.close()


# 3. Distribution
def plot_distribution(df):
    plt.figure()
    plt.hist(df['Temperature'], bins=30)
    plt.title("Temperature Distribution")

    plt.savefig("outputs/graphs/distribution.png")
    plt.close()


# 4. Variability
def plot_variability(df):
    std = df.groupby('Year')['Temperature'].std()

    plt.figure()
    plt.plot(std.index, std.values)
    plt.title("Yearly Variability")

    plt.savefig("outputs/graphs/variability.png")
    plt.close()


# 5. Smooth Trend
def plot_smooth_trend(df):
    plt.figure()
    plt.plot(df['Date'], df['RollingAvg'])
    plt.title("Smoothed Trend")

    plt.savefig("outputs/graphs/smooth_trend.png")
    plt.close()


# 6. Anomaly Count
def plot_anomaly_count(df):
    anomalies = df['Anomaly'].notna().sum()
    normal = len(df) - anomalies

    plt.figure()
    plt.bar(['Normal', 'Anomalies'], [normal, anomalies])
    plt.title("Anomaly Count")

    plt.savefig("outputs/graphs/anomaly_count.png")
    plt.close()
