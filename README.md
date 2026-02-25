# 🌞 Rooftop Solar PV Site Identification & Ranking — University of Lagos Campus

> **Final Year Project** | Department of Electrical and Electronics Engineering, University of Lagos  
> **Author:** Ahmed Tijani Ayobami | **Supervisor:** Prof. Peter O. Oluseyi | **Year:** 2025

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Problem Statement](#-problem-statement)
- [Objectives](#-objectives)
- [Methodology](#-methodology)
- [Key Results](#-key-results)
- [Top Ranked Buildings](#-top-ranked-buildings)
- [Financial Highlights](#-financial-highlights)
- [Repository Structure](#-repository-structure)
- [Requirements & Installation](#-requirements--installation)
- [Usage](#-usage)
- [Tools & Technologies](#-tools--technologies)
- [Limitations & Future Work](#-limitations--future-work)
- [Keywords](#-keywords)

---

## 🔍 Project Overview

Nigeria, like many developing nations, faces a persistent energy crisis — unreliable grid supply, rising electricity costs, and an over-dependence on diesel generators. University campuses, with their high energy demands and large building footprints, are particularly vulnerable to these challenges.

This project presents a **data-driven, integrated framework** for identifying and ranking the rooftops of all buildings on the University of Lagos (UNILAG) campus for solar photovoltaic (PV) deployment. The goal is to determine *which rooftops are most suitable* for solar installation and *in what order they should be prioritized*, to maximize energy resilience and financial return.

The study goes beyond simply estimating solar potential — it combines **geospatial mapping**, **machine learning-based energy prediction**, **techno-economic financial analysis**, and **multi-criteria decision analysis (MCDA)** into one unified pipeline, producing a ranked, actionable deployment plan for the university.

---

## ⚡ Problem Statement

University campuses in Nigeria increasingly experience unreliable grid power, forcing dependence on costly and polluting diesel generators. While rooftop solar PV can provide a clean and continuous alternative, not all buildings are equally suitable for installation. Factors such as roof size, slope, shading, orientation, and structural integrity vary significantly from building to building. Without a systematic, data-driven assessment, deploying solar PV on campus is guesswork — resources may be misallocated on suboptimal rooftops while highly suitable ones are overlooked.

Previous studies on campus solar potential often estimate total energy yield but lack a **decision-support framework** that integrates geospatial analysis, financial modeling, and multi-criteria ranking into a single actionable tool. This project addresses that gap.

---

## 🎯 Objectives

1. Assess and analyze comprehensive geospatial data on all campus rooftops, including dimensions, orientation, structural integrity, and solar irradiance, using high-resolution satellite imagery and GIS tools.
2. Develop and train a machine learning model (XGBoost) to predict annual solar energy generation for each rooftop.
3. Conduct a full techno-economic analysis per rooftop, including CAPEX, OPEX, NPV, LCOE, Payback Period, and ROI.
4. Apply a Multi-Criteria Decision Analysis (MCDA) framework using AHP-TOPSIS to rank rooftops based on both technical and financial criteria.
5. Produce a prioritized rooftop deployment plan that supports campus energy resilience and net-zero building goals.

---

## 🔧 Methodology

The project followed a five-stage pipeline:

### 1. 🗺️ Geospatial Rooftop Mapping
- **Tools:** ArcGIS, QGIS, Google Street View, satellite imagery
- All **135 campus buildings** were manually digitized in QGIS, with rooftop polygons carefully drawn to match visible boundaries from satellite imagery.
- Complex roof structures were divided into multiple planes where necessary.
- A **slope scoring system (1–5)** was developed to assess rooftop suitability based on tilt, orientation, height, shading from neighboring structures, and vegetation cover.
  - Score 5 = flat/moderately sloped, unshaded, highly suitable
  - Score 1 = steep, heavily shaded, unsuitable
- A suitability raster map (0.5m resolution) was generated to visually classify rooftop quality across campus.
- Google Street View was used to validate digitized rooftop boundaries and confirm physical accessibility.

### 2. ☀️ Solar Irradiance & Energy Estimation
- **Tool:** PVsyst simulation software
- Monthly and annual Global Horizontal Irradiance (GHI) data was collected for the Lagos area.
- Annual solar energy output per rooftop was calculated using:

  ```
  E_monthly = A_roof × GHI_monthly × η
  ```

  where `η = 0.16` (panel efficiency × performance ratio of 0.75 × 18% system losses).

- Deployable rooftop area was adjusted for:
  - Structural load limits (based on slope score category)
  - Setback requirements (maintenance walkways, edge clearances)
  - Panel spacing for ventilation and access

### 3. 🤖 Machine Learning — XGBoost Energy Prediction
- **Features used:** Rooftop area (m²), Slope Score (1–5), Annual GHI (kWh/m²/year)
- **Target variable:** Predicted Annual Energy Output (kWh/year)
- **Model:** XGBoost Regressor
  - `n_estimators = 100`, `learning_rate = 0.1`, `max_depth = 4`
  - 80/20 train-test split with `random_state = 42`
- **Performance:**
  - R² Score: **0.9441** (model explains 94.4% of variance in rooftop solar output)
  - MAE: **9,725.27 kWh** (acceptable margin given most rooftops exceed 100,000 kWh/year)
- Feature importance analysis confirmed **rooftop area** as the dominant predictor (score: 723), with GHI Annual (11) and Slope Score (3) providing meaningful secondary contributions — reflecting the physical reality that system capacity is primarily driven by available roof space.
- The trained model was applied to all 135 rooftops to generate campus-wide predictions.
- Predictions were validated against PVsyst analytical results — deviations were generally within **±3%**.

**Feature Importance Chart:**

![Feature Importance](outputs/feature_importance.png)

### 4. 💰 Financial Analysis
The following financial indicators were computed for every rooftop:

| Metric | Description |
|---|---|
| **CAPEX** | Total upfront cost: panels + inverters + BOS + installation + 30% contingency |
| **OPEX** | Annual maintenance cost = 1.5% of CAPEX |
| **LCOE** | Levelized Cost of Electricity over 20-year system lifetime (₦/kWh) |
| **NPV** | Net Present Value of lifetime energy savings, discounted to present |
| **Payback Period** | Years to recover initial CAPEX from net annual savings |
| **ROI** | Return on Investment over 20-year project horizon |

Financial assumptions were benchmarked against current Nigerian market data. Grid tariff of ₦70–₦80/kWh was used as the reference for savings computation.

Three commercial PV module options were evaluated for module allocation:
- **Neosun NS-450M** — 22.7% efficiency, 450W, 2,278 × 1,134 mm
- **Maysun HJT-520W** — 21.2% efficiency, 520W, 1,960 × 1,134 mm
- **SunPower P5-535W** — 20.6% efficiency, 535W, 2,384 × 1,092 mm

### 5. 📊 Multi-Criteria Decision Analysis (AHP-TOPSIS)
- **Method:** TOPSIS (Technique for Order of Preference by Similarity to Ideal Solution)
- **Criteria used for ranking:**

| Criteria | Type | Weight Rationale |
|---|---|---|
| Slope Score | Technical | Highest weight — determines structural and physical feasibility |
| NPV | Financial | High weight — long-term profitability indicator |
| ROI | Financial | High weight — investor attractiveness |
| LCOE | Financial (cost) | Lower is better — cost competitiveness |
| Payback Period | Financial (cost) | Lower is better — capital recovery speed |

- Criteria were normalized using **vector normalization** to ensure fair comparison across different units.
- Weights were assigned using **AHP (Analytic Hierarchy Process)**.
- Each building was assigned a **Closeness Coefficient (Cᵢ)** ranging from 0 to 1 — the closer to 1, the more suitable the rooftop.
- Final rooftop rankings were produced in descending order of Cᵢ.

---

## 📈 Key Results

| Metric | Value |
|---|---|
| Total buildings assessed | **135** |
| Combined campus solar potential | **~14.0 GWh/year** (14,003,339 kWh) |
| Energy output range | **4,251 – 969,448 kWh/year** per rooftop |
| Average output per rooftop | **~103,728 kWh/year** |
| XGBoost R² Score | **0.9441** |
| XGBoost MAE | **9,725.27 kWh** |
| LCOE range | **₦50 – ₦70 /kWh** |
| Payback period range | **3.5 – 6 years** |
| ROI (majority of rooftops) | **>70% over 20 years** |
| Top ROI (best rooftops) | **>120% over 20 years** |
| NPV (top rooftops) | **>₦100 million** |

> 💡 Several campus buildings were found capable of achieving **net-zero energy** status — generating as much electricity from rooftop solar as they consume annually.

**Model Training Output (Terminal):**

![Model Output](outputs/model_output.png)

> The terminal output confirms the model trained successfully with **MAE: 9,725.27 kWh** and **R² Score: 0.9441**, and that all output files were generated correctly.

---

## 🏆 Top Ranked Buildings

The following buildings achieved the highest TOPSIS closeness coefficients, indicating the strongest combined technical and financial suitability:

| Rank | Building | Closeness Coefficient (Cᵢ) |
|---|---|---|
| 1 | Tayo Aderinoku Lecture Theatre | 0.7879 |
| 2 | Systems Engineering Control Laboratory | 0.5578 |
| 3 | Medical Center Building | — |
| 4 | D.K. Olukoya Central Research & Reference Laboratories | — |
| 5 | J.F. Ade Ajayi Auditorium | — |

> Note: The J.F. Ade Ajayi Auditorium recorded the highest CAPEX at ₦308.67 million but also delivered the strongest NPV and ROI, making it a top priority for the first phase of deployment.

Buildings ranked lower despite high raw energy output (e.g., Indomie Bridge, Rahman Bello Hall) scored lower due to shading, poor roof orientation, complex geometry, or structural constraints — demonstrating that the MCDA framework correctly avoids overvaluing large but impractical rooftops.

---

## 💵 Financial Highlights

- **LCOE (₦50–₦70/kWh)** is competitive against the prevailing grid tariff of ₦70–₦80/kWh, making solar deployment economically attractive.
- **Payback periods of 3.5–6 years** compare favorably to the international unsubsidized benchmark of 7–10 years.
- **Positive NPVs** were recorded for the majority of rooftops, confirming long-term financial sustainability.
- Recommended deployment strategy: **phased approach** — begin with high-ranking rooftops (Auditorium, Main Library, Staff School), then progressively expand to medium and smaller rooftops to maximize distributed generation.

---

## 📁 Repository Structure

```
rooftop-solar-pv-ranking-unilag/
│
├── data/
│   ├── ML_Training_Dataset.xlsx          # Input features: rooftop area, slope score, GHI
│   └── Predicted_Energy_Output.xlsx      # XGBoost predictions for all 135 rooftops
│
├── model/
│   └── trained_rooftop_model.pkl         # Saved trained XGBoost model
│
├── outputs/
│   ├── feature_importance.png            # XGBoost feature importance chart
│   └── Screenshot 2025-07-28 214944.png  # Prediction results screenshot
│
├── reports/
│   └── Solar_Model_Analysis_Report.pdf   # Full model analysis report
│
├── src/
│   └── solar_predictor.py                # Main ML pipeline script
│
├── .gitignore
└── README.md
```

---

## ⚙️ Requirements & Installation

### Prerequisites
- Python 3.8+
- pip

### Install dependencies

```bash
pip install xgboost scikit-learn pandas openpyxl matplotlib joblib
```

Or install from a requirements file:

```bash
pip install -r requirements.txt
```

**`requirements.txt`:**
```
xgboost>=1.7.0
scikit-learn>=1.2.0
pandas>=1.5.0
openpyxl>=3.0.0
matplotlib>=3.6.0
joblib>=1.2.0
```

---

## 🚀 Usage

### Train the model and generate predictions

```bash
cd src
python solar_predictor.py
```

This will:
1. Load `ML_Training_Dataset.xlsx` from the `data/` directory
2. Train the XGBoost model on 80% of the data
3. Evaluate on the remaining 20% and print MAE and R² scores
4. Save the trained model to `model/trained_rooftop_model.pkl`
5. Generate and save the feature importance chart to `outputs/feature_importance.png`
6. Apply the model to all 135 rooftops and export predictions to `data/Predicted_Energy_Output.xlsx`

### Load and use the saved model

```python
import joblib
import pandas as pd

# Load model
model = joblib.load("model/trained_rooftop_model.pkl")

# Predict for a new rooftop
new_rooftop = pd.DataFrame({
    'Area_m2': [420],
    'SlopeScore': [4],
    'GHI_Annual': [1850]
})

predicted_energy = model.predict(new_rooftop)
print(f"Predicted Annual Energy: {predicted_energy[0]:,.2f} kWh")
```

---

## 🛠️ Tools & Technologies

| Tool / Library | Purpose |
|---|---|
| **Python** | Core programming language |
| **XGBoost** | Machine learning — energy prediction model |
| **scikit-learn** | Model evaluation, train/test split |
| **pandas** | Data manipulation and analysis |
| **matplotlib** | Visualization — feature importance charts |
| **joblib** | Model serialization (save/load .pkl) |
| **ArcGIS / QGIS** | Geospatial rooftop digitization and mapping |
| **Google Street View** | Rooftop validation and accessibility checks |
| **PVsyst** | Solar yield simulation and irradiance modeling |
| **Microsoft Excel** | Data collection, financial modeling |

---

## ⚠️ Limitations & Future Work

### Limitations
- LiDAR data was unavailable; rooftops were digitized manually from satellite imagery, introducing potential measurement error on complex structures.
- A generic PV module was used in the baseline assessment. Real-world deployment requires exact module specifications for precise sizing.
- Financial assumptions (tariff rates, discount rates) reflect conditions at the time of study and may shift over time.
- The study scope is limited to the University of Lagos campus; generalizability to other campuses would require replication of the geospatial mapping step.

### Recommended Future Work
- Integrate **battery storage modeling** to evaluate energy self-sufficiency and grid-independence scenarios.
- Explore **microgrid design** to connect top-ranked buildings into a campus-wide resilient energy network.
- Extend the methodology to **other Nigerian universities** to test broader applicability.
- Incorporate **long-term monitoring data** from operational PV systems to refine energy yield projections.
- Investigate **green bond financing** and **public-private partnership** models to reduce CAPEX barriers.
- Apply **deep learning** (e.g., CNN on satellite imagery) for automated rooftop segmentation instead of manual digitization.

---

## 🔑 Keywords

`Solar PV` · `Rooftop Assessment` · `Geospatial Analysis` · `XGBoost` · `Machine Learning` · `TOPSIS` · `AHP` · `MCDA` · `Techno-Economic Analysis` · `Campus Energy` · `Net-Zero Buildings` · `Renewable Energy` · `University of Lagos` · `Nigeria` · `Energy Resilience` · `PVsyst` · `GIS` · `QGIS` · `ArcGIS`

---

## 📄 Citation

If you find this work useful, please cite:

```
Ahmed, T. A. (2025). Identification and Ranking of Building Rooftops for the 
Deployment of Solar PV Systems for Resilient Energy Supply in a University Campus. 
B.Sc. Final Year Project, Department of Electrical and Electronics Engineering, 
University of Lagos. Supervised by Prof. Peter O. Oluseyi.
```

---

*This project was submitted in partial fulfillment of the requirements for the award of the Bachelor of Science (B.Sc.) degree in Electrical and Electronics Engineering, University of Lagos, September 2025.*