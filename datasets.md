
# Multimodal Machine Learning for Poverty Mapping

A technical architecture for predicting poverty and generating decision-support outputs (heatmaps, MPI scores, welfare targeting) by fusing satellite imagery, socioeconomic survey data, and environmental/climate data.

## Architecture Overview

The pipeline has 4 stages:

1. **Multimodal Data Acquisition** — collects spatial imagery, socioeconomic surveys, and environmental/climate data
2. **Multimodal Feature Fusion** — concatenates image embeddings (from a CV pipeline) with engineered socioeconomic vectors (from a tabular pipeline)
3. **Modeling & Validation** — trains Gradient Boosted Trees and Deep Neural Networks in parallel, validated via SHAP interpretability and spatial k-fold cross-validation
4. **Decision Support Outputs** — produces poverty heatmaps, MPI score predictions, and welfare allocation recommendations

---

## 1. Data Sources

### 1.1 Satellite Imagery

| Data | Source | Link |
|---|---|---|
| Nighttime Lights (VIIRS) | NOAA/NCEI | https://eogdata.mines.edu/products/vnl/ |
| Nighttime Lights (via Earth Engine) | Google Earth Engine | `NOAA/VIIRS/DNB/MONTHLY_V1/VCMSLCFG` |
| Sentinel-2 (10m optical) | Copernicus Data Space | https://dataspace.copernicus.eu/ |
| Sentinel-2 (via Earth Engine) | Google Earth Engine | `COPERNICUS/S2_SR_HARMONIZED` |
| Sentinel-2 (via AWS) | AWS Open Data | `sentinel-s2-l2a` bucket |
| Landsat-9 | USGS EarthExplorer | https://earthexplorer.usgs.gov/ |
| Landsat-9 (via Earth Engine) | Google Earth Engine | `LANDSAT/LC09/C02/T1_L2` |
| Roads & Buildings (roof/road proxy) | OpenStreetMap | https://www.openstreetmap.org/ (use `osmnx`) |

### 1.2 Socioeconomic / Poverty Data

**Official surveys (gold standard, free registration required):**

| Data | Source | Link |
|---|---|---|
| DHS (Demographic and Health Surveys) | DHS Program | https://dhsprogram.com/data/ |
| LSMS / LSMS-ISA | World Bank | https://www.worldbank.org/en/programs/lsms |
| Household amenities/assets | HDX | https://data.humdata.org/ |

**Kaggle (no registration hurdle — good for prototyping):**

| Dataset | Link |
|---|---|
| Global Poverty and Inequality Dataset (World Bank) | https://www.kaggle.com/datasets/utkarshx27/global-poverty-and-inequality-dataset |
| World Bank Subnational Poverty Data | https://www.kaggle.com/datasets/brookewatson/worldbank-subnational-poverty |
| Poverty and Equity Database (World Bank) | https://www.kaggle.com/theworldbank/poverty-and-equity-database |
| World Bank's Poverty and Equity Metrics | https://www.kaggle.com/datasets/carrie1/the-world-banks-poverty-and-equity-metrics |
| World Development Indicators (incl. MPI headcount ratio) | https://www.kaggle.com/datasets/nicolasgonzalezmunoz/world-bank-world-development-indicators |
| World Development Indicators (original WB source) | https://www.kaggle.com/datasets/theworldbank/world-development-indicators |
| Poverty Probability Index & Economic Indicators | https://www.kaggle.com/datasets/johnnyyiu/predicting-poverty |
| World Poverty Data | https://www.kaggle.com/datasets/eishkaran/world-poverty-data |
| Regression Dataset for Household Income Analysis | https://www.kaggle.com/datasets/stealthtechnologies/regression-dataset-for-household-income-analysis |
| Income-Expenditure Dataset | https://www.kaggle.com/datasets/saurav9786/incomeexpenditure-dataset |
| GDP & Household Consumption Expenditure (India) | https://www.kaggle.com/datasets/avinandandutta/gdp-and-household-consumption-expenditure-data-ind |
| US Household Income Statistics (with geo-locations) | https://www.kaggle.com/datasets/goldenoakresearch/us-household-income-stats-geo-locations |
| Adult Census Income | https://www.kaggle.com/competitions/census-income/data |

### 1.3 Environmental & Climate Data

| Data | Source | Link |
|---|---|---|
| NDVI / Vegetation Index | MODIS via Google Earth Engine | `MODIS/061/MOD13Q1` |
| NDVI (raw) | NASA Earthdata | https://earthdata.nasa.gov/ |
| Rainfall & Drought (CHIRPS) | Climate Hazards Group | https://www.chc.ucsb.edu/data/chirps |
| Rainfall (via Earth Engine) | Google Earth Engine | `UCSB-CHG/CHIRPS/DAILY` |
| Soil Moisture | NASA SMAP | https://smap.jpl.nasa.gov/data/ |
| Land Surface Temperature (LST) | MODIS via Earth Engine | `MODIS/061/MOD11A1` |
| Predict Droughts using Weather & Soil Data (Kaggle) | Kaggle | https://www.kaggle.com/datasets/cdminix/us-drought-meteorological-data |
| Rainfall Time Series (Kaggle) | Kaggle | https://www.kaggle.com/datasets/poojag718/rainfall-timeseries |

---

## 2. Pipeline Components

### Computer Vision Pipeline
- **Models:** ResNet, Vision Transformers (ViT)
- **Techniques:** spatial feature extraction, transfer learning / pre-training
- **Input:** satellite imagery
- **Output:** dense image embeddings

### Tabular Preprocessing Pipeline
- **Missing data:** KNN / MICE imputation
- **Encoding:** one-hot encoding, feature scaling
- **Spatial alignment:** aggregation to grid level (to match satellite pixel grids)
- **Input:** socioeconomic + environmental data
- **Output:** engineered socioeconomic vectors

### Feature Fusion
- Concatenation of dense image embeddings + engineered socioeconomic vectors into a single feature representation

### Modeling
- **Gradient Boosted Trees:** XGBoost, LightGBM, Random Forest ensembles (optimized for tabular features)
- **Deep Neural Networks:** multimodal deep ensembles, Graph Neural Networks (GNNs) for capturing spatial dependency

### Interpretability & Validation
- **SHAP** (Shapley Additive exPlanations) for feature attribution
- **Spatial K-Fold Cross-Validation** to prevent geographic overfitting

### Outputs
- High-resolution poverty heatmaps (village/district level)
- Multidimensional Poverty Index (MPI) score prediction
- Government-targeted welfare allocation & relief planning recommendations

---

## 3. Recommended Tooling

**Google Earth Engine (GEE)** is the recommended platform for pulling nighttime lights, Sentinel-2, Landsat, MODIS NDVI/LST, and CHIRPS rainfall in one place via a Python/JavaScript API — avoids manually downloading raw satellite imagery.

---

## Notes

- DHS/LSMS survey microdata require free registration due to household-level privacy protections; they are not redistributable on Kaggle.
- Kaggle datasets above are suitable for prototyping and demos; for production or research-grade poverty prediction, official DHS/LSMS/World Bank sources are preferred for ground-truth labels.
