from scripts.generate_data import generate_data
from src.data_loader import load_data
from src.preprocessing import clean_data
from src.feature_engineering import add_features
from src.analysis import detect_anomalies
from src.visualization import (
    plot_trend_anomaly,
    plot_heatmap,
    plot_distribution,
    plot_variability,
    plot_smooth_trend,
    plot_anomaly_count
)

# Step 1: Generate data
generate_data()

# Step 2: Load data
df = load_data("data/raw/climate.csv")

# Step 3: Clean
df = clean_data(df)

# Step 4: Features
df = add_features(df)

# Step 5: Anomalies
df = detect_anomalies(df)

# Step 6: Save anomaly table
df[df['Anomaly'].notna()].to_csv("outputs/tables/anomalies.csv", index=False)

# Step 7: Generate all graphs
plot_trend_anomaly(df)
plot_heatmap(df)
plot_distribution(df)
plot_variability(df)
plot_smooth_trend(df)
plot_anomaly_count(df)

print("✅ All PNG files generated in outputs/graphs/")
