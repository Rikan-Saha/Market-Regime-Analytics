import yaml
from src.data_loader import load_data
from src.feature_engineering import build_features
from src.scaler import scale_features
from src.clustering import run_clustering
from src.forecasting import run_forecasting

def load_config():
    with open("config/config.yaml", "r") as f:
        return yaml.safe_load(f)

def main():
    config = load_config()

    print("🔹 Loading data...")
    df = load_data(config)

    print("🔹 Engineering features...")
    features = build_features(df, config)

    print("🔹 Scaling features...")
    scaled = scale_features(features)

    print("🔹 Running clustering...")
    regimes = run_clustering(scaled, config)

    print("🔹 Running forecasting...")
    forecasts = run_forecasting(features, config)

    print("✅ Pipeline completed successfully!")

if __name__ == "__main__":
    main()
    
    from src.db import read_table
    print(read_table("macro_features").head())
    print(read_table("regime_labels").head())