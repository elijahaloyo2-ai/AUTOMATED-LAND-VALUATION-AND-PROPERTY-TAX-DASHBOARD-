import argparse
import json
import os
import joblib
import pandas as pd
import geopandas as gpd
from shapely.geometry import Polygon, mapping
from sklearn.ensemble import RandomForestRegressor

REQUIRED_COLS = ["plot_size_m2", "dist_to_urban_km", "road_access_score"]


def create_sample_gdf() -> gpd.GeoDataFrame:
    base_coords = [
        (34.45, -0.95),
        (34.46, -0.95),
        (34.46, -0.96),
        (34.45, -0.96),
        (34.45, -0.95),
    ]
    features = []
    for i in range(1, 21):
        offset = (i % 4) * 0.012
        shift = (i // 4) * 0.012
        poly_coords = [(lng + offset, lat - shift) for lng, lat in base_coords]
        plot_size = round(450 + (i * 115.5), 2)
        dist_urban = round(0.8 + ((21 - i) * 0.35), 2)
        road_score = (i % 5) + 1
        market_val = round(
            (plot_size * 18.5) + (road_score * 3200.0) - (dist_urban * 1100.0) + 12000.0,
            2,
        )
        features.append({
            "type": "Feature",
            "geometry": mapping(Polygon(poly_coords)),
            "properties": {
                "parcel_id": f"PRC-{100 + i}",
                "plot_size_m2": plot_size,
                "dist_to_urban_km": dist_urban,
                "road_access_score": road_score,
                "market_value": market_val,
            },
        })
    return gpd.GeoDataFrame.from_features(features, crs="EPSG:4326")


def load_or_train_model(model_path: str):
    if os.path.exists(model_path):
        return joblib.load(model_path)

    os.makedirs(os.path.dirname(model_path) or ".", exist_ok=True)
    default_gdf = create_sample_gdf()
    X = default_gdf[REQUIRED_COLS]
    y = default_gdf["market_value"]

    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    joblib.dump(model, model_path)
    return model


def main():
    parser = argparse.ArgumentParser(description="Automated Land Valuation & Tax CLI")
    parser.add_argument("--input", type=str, default=None, help="Path to input GeoJSON or CSV file")
    parser.add_argument("--output", type=str, default="assessed_parcels.geojson", help="Path to save assessed output")
    parser.add_argument("--tax-rate", type=float, default=1.0, help="Annual property tax rate percentage")
    parser.add_argument("--model", type=str, default="model/valuation_model.pkl", help="Path to saved model .pkl")
    args = parser.parse_args()

    model = load_or_train_model(args.model)

    if args.input:
        if args.input.lower().endswith(".csv"):
            df = pd.read_csv(args.input)
        else:
            df = gpd.read_file(args.input)
    else:
        df = create_sample_gdf()

    missing_cols = [col for col in REQUIRED_COLS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Input file is missing required columns: {missing_cols}. Expected: {REQUIRED_COLS}")

    df["predicted_value"] = model.predict(df[REQUIRED_COLS]).round(2)
    df["calculated_tax"] = (df["predicted_value"] * (args.tax_rate / 100.0)).round(2)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    if args.output.lower().endswith(".csv") or not isinstance(df, gpd.GeoDataFrame):
        out_df = pd.DataFrame(df.drop(columns=["geometry"], errors="ignore"))
        out_df.to_csv(args.output, index=False)
    else:
        df.to_file(args.output, driver="GeoJSON")

    summary = {
        "status": "success",
        "total_parcels_assessed": int(len(df)),
        "tax_rate_percent": args.tax_rate,
        "total_estimated_land_value": round(float(df["predicted_value"].sum()), 2),
        "projected_annual_revenue": round(float(df["calculated_tax"].sum()), 2),
        "output_file": args.output,
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
