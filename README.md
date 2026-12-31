# Automated Land Valuation & Property Tax Estimator (CAMA)

A Computer-Assisted Mass Appraisal (CAMA) and property tax forecasting pipeline built with **GeoPandas**, **Scikit-Learn**, and **Shapely**. It uses a **Random Forest Regressor** trained on spatial parcel attributes (`plot_size_m2`, `dist_to_urban_km`, `road_access_score`) to predict land market values and compute municipal annual property tax rolls across GeoJSON and CSV datasets.

> **AI Agent Ready:** This tool is also packaged as an autonomous AI coding agent skill on **Agensi.io** (`spatial-land-valuation-cama`).

---

## System Architecture

![System Architecture](assets/architecture.png)

The pipeline processes spatial parcel data across four modular stages:

1. **Spatial Input Layer:** Ingests parcel polygons or tabular records (`.geojson`, `.json`, or `.csv`) containing key spatial predictors (`plot_size_m2`, `dist_to_urban_km`, `road_access_score`), or generates synthetic baseline parcels automatically when run without arguments.
2. **Spatial ML Engine:** Trains and serializes a **Random Forest Regressor** (`model/valuation_model.pkl`) with automated train/test split evaluation (**$R^2$** and **RMSE** metrics via `scripts/train.py`).
3. **Mass Appraisal & Tax Calculator:** Predicts parcel-level market values (`predicted_value`) and applies configurable annual millage rates (`--tax-rate`) to compute parcel taxes (`calculated_tax`) and total municipal revenue projections.
4. **Deliverables & Agent Output:** Exports enriched spatial datasets (`assessed_parcels.geojson` or `.csv`) alongside a structured `stdout` JSON summary for AI coding agents and downstream GIS workflows.

---

## Repository Structure

```text
AUTOMATED-LAND-VALUATION-AND-PROPERTY-TAX-DASHBOARD-/
├── README.md                         # Project documentation & system architecture
├── SKILL.md                          # AI coding agent instructions (Agensi.io)
├── requirements.txt                  # Python dependencies (geopandas, scikit-learn, joblib, shapely, pandas)
├── assets/
│   └── architecture.png              # 4-stage system architecture diagram
├── data/
│   └── sample_parcels.geojson        # Sample 20-parcel CAMA training & evaluation dataset
└── scripts/
    ├── predict_valuation.py          # Core CLI batch valuation & property tax engine
    ├── train.py                      # Custom Random Forest model training & evaluation CLI
    └── generate_mock_data.py         # Synthetic land parcel generator
```

---

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Batch Land Valuation & Tax Roll Assessment
```bash
python scripts/predict_valuation.py \
  --input data/sample_parcels.geojson \
  --tax-rate 1.0 \
  --output outputs/assessed_parcels.geojson
```

### 3. Train Custom Model on Historical Sales Data
```bash
python scripts/train.py \
  --data data/sample_parcels.geojson \
  --model-out model/valuation_model.pkl
```

---

## Output Schema

| Column | Type | Description |
| :--- | :--- | :--- |
| `parcel_id` | `string` | Unique identifier for the land parcel |
| `plot_size_m2` | `float` | Land area in square meters |
| `dist_to_urban_km` | `float` | Distance to nearest urban center in kilometers |
| `road_access_score` | `int` | Road connectivity rating (`1` to `5`) |
| `predicted_value` | `float` | Model-estimated fair market value |
| `calculated_tax` | `float` | Annual property tax liability at specified `--tax-rate` |

---

## Author
**Elijah Aloyo** — Geospatial Data Scientist & Developer (BSc Geoinformatics)  
GitHub: [@elijahaloyo2-ai](https://github.com/elijahaloyo2-ai)
