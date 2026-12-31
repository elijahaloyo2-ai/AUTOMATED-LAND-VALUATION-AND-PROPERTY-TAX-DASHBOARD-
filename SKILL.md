---
name: spatial-land-valuation-cama
description: Computer-Assisted Mass Appraisal (CAMA) tool that uses a spatial Random Forest model to predict property market values and calculate annual property taxes from GeoJSON or CSV parcel data.
---

# Automated Land Valuation & Property Tax Estimator

This skill runs a spatial machine learning pipeline to estimate property market values and compute annual property tax assessments for land parcels.

## Prerequisites & Setup

Ensure Python 3.9+ is installed, then install the required dependencies:

```bash
pip install -r requirements.txt
```

## Available Scripts

All scripts are located in the `scripts/` directory:

1. **`scripts/predict_valuation.py` (Primary Execution Script):** Loads parcel data (`.geojson`, `.json`, or `.csv`), predicts market values using a Random Forest Regressor, calculates property tax based on a configurable rate, and exports the assessed dataset plus a JSON summary.
2. **`scripts/train.py`:** Trains the Random Forest valuation model on custom labeled parcel data and saves it to `model/valuation_model.pkl`.
3. **`scripts/generate_mock_data.py`:** Generates sample GeoJSON parcel polygons (`data/sample_parcels.geojson`) for testing.

## Usage Instructions

### 1. Run Property Valuation & Tax Assessment
To assess a parcel dataset (if no saved model exists, the script will automatically train a baseline model before predicting):

```bash
python scripts/predict_valuation.py --input data/sample_parcels.geojson --output assessed_parcels.geojson --tax-rate 1.0
```

**Arguments:**
* `--input` (Optional): Path to input `.geojson`, `.json`, or `.csv` file. If omitted, the script generates and evaluates default sample parcels.
* `--output` (Optional): Path to save the output file (supports `.geojson` or `.csv`). Defaults to `assessed_parcels.geojson`.
* `--tax-rate` (Optional): Annual property tax rate percentage (e.g., `1.0` for 1.0%). Defaults to `1.0`.
* `--model` (Optional): Path to a trained `.pkl` model file. Defaults to `model/valuation_model.pkl`.

### Required Input Schema
Your input file must contain the following feature columns:
* `plot_size_m2` (float): Area of the land parcel in square meters.
* `dist_to_urban_km` (float): Distance from the parcel to the nearest urban center in kilometers.
* `road_access_score` (int/float): Accessibility rating (e.g., 1 to 5).
* `parcel_id` (string, optional): Unique identifier for each plot.

### 2. Train on Custom Market Data (Optional)
If the user provides historical sales data containing a `market_value` target column, retrain the model first:

```bash
python scripts/train.py --data data/sample_parcels.geojson --model-out model/valuation_model.pkl
```

## Output Format
* Saves the enriched spatial dataset containing `predicted_value` and `calculated_tax` columns to the specified `--output` path.
* Prints a structured JSON summary to `stdout` with `total_parcels_assessed`, `total_estimated_land_value`, `projected_annual_revenue`, and `output_file` so the agent can immediately report results to the user.
