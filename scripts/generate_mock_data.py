import argparse
import os
import sys

sys.path.append(os.path.dirname(__file__))
from predict_valuation import create_sample_gdf


def main():
    parser = argparse.ArgumentParser(description="Generate sample parcel GeoJSON dataset")
    parser.add_argument("--out", type=str, default="data/sample_parcels.geojson", help="Output GeoJSON path")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    gdf = create_sample_gdf()
    gdf.to_file(args.out, driver="GeoJSON")
    print(f"Generated {len(gdf)} sample parcels at {args.out}")


if __name__ == "__main__":
    main()
