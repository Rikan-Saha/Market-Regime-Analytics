# 📊 Market Regime Analytics & Forecasting System

## 🚀 Project Overview

This project builds an end-to-end analytics pipeline to identify macroeconomic market regimes and generate forward-looking forecasts using economic indicators such as GDP growth, inflation, and unemployment.

The system integrates **Python (data engineering & modeling)**, **SQLite (data storage)**, and **Power BI (visualization)** to deliver an interactive and insight-driven analytics solution.

---

## 🎯 Business Objective

To analyze macroeconomic indicators and classify different economic regimes (e.g., Expansion, Recession, Stagflation, Recovery), enabling better understanding of economic cycles and supporting data-driven decision-making.

---

## 🏗️ Project Architecture

```
Data Source (IMF WEO)
        ↓
Data Cleaning & Transformation (Python)
        ↓
Feature Engineering
        ↓
Clustering (Regime Detection)
        ↓
Forecasting (Time Series)
        ↓
SQLite Database Storage
        ↓
Power BI Dashboard
```

---

## 📂 Project Structure

```
Project2/
│
├── data/
│   └── IMF_WEO.csv
│
├── outputs/
│   └── market_regime.db
│
├── pipeline/
│   └── run_pipeline.py
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── feature_engineering.py
│   ├── scaler.py
│   ├── clustering.py
│   ├── forecasting.py
│   └── db.py
│
├── config.yaml
├── Market Regime Analysis.pdf
├── Macroeconomic Regime - Dashboard.pbix
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/market-regime-analytics.git
cd market-regime-analytics
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv env
env\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirement.txt
```

---

## ▶️ How to Run the Project

### Step 1: Update Configuration

Edit `config.yaml`:

```yaml
data:
  input_path: "data/IMF_WEO.csv"
  country: "India"
```

---

### Step 2: Run Pipeline

```bash
python -m pipeline.run_pipeline
```

---

### ✅ Expected Output

```
🔹 Loading data...
🔹 Engineering features...
🔹 Scaling features...
🔹 Running clustering...
🔹 Running forecasting...
✅ Pipeline completed successfully!
```

---

### Step 3: Output Generated

* SQLite Database:

```
outputs/market_regime.db
```

* Tables Created:

  * `macro_features`
  * `regime_labels`
  * `forecast_outputs`
  * `scaled_features`

---

## 📊 Power BI Integration

Power BI is connected to the SQLite database using Python scripting.

### Sample Script:

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect("outputs/market_regime.db")

macro = pd.read_sql("SELECT * FROM macro_features", conn)
forecast = pd.read_sql("SELECT * FROM forecast_outputs", conn)

macro
```

---

## 📈 Dashboard Features

* Macroeconomic trend analysis
* Regime classification visualization
* Scatter-based regime distribution
* Forecast projections (GDP, Inflation, Unemployment)
* Interactive slicers and filters

---

## 🧠 Key Concepts Used

* Time Series Analysis
* Feature Engineering
* K-Means Clustering
* Forecasting Models (ARIMA/Statistical)
* Data Modeling (SQL + Power BI)

---

## 🔥 Key Highlights

* End-to-end pipeline from raw data to dashboard
* Dynamic handling of real-world macroeconomic data
* Integration of ML outputs into BI tools
* Interactive and user-friendly visualization

---

## 💼 Business Impact

* Helps identify economic cycles
* Supports macro-level decision-making
* Enables forward-looking economic insights

---

## 🚀 Future Enhancements

* Add more countries for comparative analysis
* Use advanced ML models (LSTM, Prophet)
* Deploy dashboard to Power BI Service
* Automate pipeline scheduling

---
## 🙏 Acknowledgment

Thank you for reviewing this project.

---