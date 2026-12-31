import argparse
import os
import joblib
import pandas as pd
import geopandas as gpd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, root_mean_squared_error


def main():
    parser = argparse.ArgumentParser(description="Train Land Valuation Random Forest Model")
    parser.add_argument("--data", type=str, default="data/sample_parcels.geojson", help="Path to training GeoJSON or CSV")
    parser.add_argument("--model-out", type=str, default="model/valuation_model.pkl", help="Output path for .pkl model")
    args = parser.parse_args()

    if args.data.lower().endswith(".csv"):
        df = pd.read_csv(args.data)
    else:
        df = gpd.read_file(args.data)

    feature_cols = ["plot_size_m2", "dist_to_urban_km", "road_access_score"]
    target_col = "market_value"

    X = df[feature_cols]
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    r2 = r2_score(y_test, preds)
    rmse = root_mean_squared_error(y_test, preds)

    os.makedirs(os.path.dirname(args.model_out) or ".", exist_ok=True)
    joblib.dump(model, args.model_out)
    print(f"Model saved to {args.model_out} | Test R2: {r2:.3f} | Test RMSE: {rmse:.2f}")


if __name__ == "__main__":
    main()
