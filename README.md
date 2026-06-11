# 💼 InvestIQ — Institutional-Grade Investment Operating System

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-App-FF4B4B.svg?style=for-the-badge&logo=streamlit&logoColor=white)](https://investiq-hvmdnppx27hznakuhm85ne.streamlit.app/)
[![XGBoost](https://img.shields.io/badge/Machine_Learning-XGBoost-orange.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://xgboost.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

🔗 **Live Application**: [investiq-hvmdnppx27hznakuhm85ne.streamlit.app](https://investiq-hvmdnppx27hznakuhm85ne.streamlit.app/)

**InvestIQ** is a state-of-the-art Quant and Portfolio Intelligence platform. Built for institutional-grade market analysis, risk assessment, and active allocation decisions, it leverages machine learning pipelines (XGBoost) and SHAP explainability to provide deep insights into equities.

---

## 🌟 Key Features

* **🎯 Investment Intelligence Center**: A high-impact executive dashboard showcasing market health indicators, regime detection (Bull/Bear/Sideways), high-conviction opportunities, and a continuous watch-list tracker.
* **📈 Market Analytics Console**: Beautiful distribution visualizations, sector-rotation heatmaps, and leaderboard tools tracking sector leadership metrics.
* **🔄 Recommendation Evolution Workstation**: Real-time evaluation of dynamic rating upgrades, downgrades, and transitions to capture momentum shifts.
* **🚨 Anomaly Intelligence Module**: Automated tracking of extreme return outliers, volatility spikes, and cross-asset risk anomalies.
* **🧠 Explainability Center**: SHAP-powered explanations detailing why individual stocks are recommended or flagged, moving away from black-box AI.

---

## 🛠️ System Architecture & Codebase Structure

The codebase is organized cleanly to separate raw/processed data, serialized ML models, exploratory work, and production app views:

```filepath
INVESTIQ/
│
├── .streamlit/
│   └── config.toml                  # Premium dark mode configuration settings
│
├── data/
│   ├── raw/                         # Raw stock data and historical Nifty50 datasets
│   └── processed/                   # Aggregated features, anomalies, and recommendation states
│
├── models/
│   ├── xgb_classifier.pkl           # XGBoost Classifier for directional probability
│   ├── xgb_regressor.pkl            # XGBoost Regressor for expected returns
│   ├── model_metrics.json           # Model validation metrics
│   └── portfolio_metrics.json       # Portfolio construction optimization metrics
│
├── notebooks/                       # 11-step Jupyter pipeline from EDA to Deployment
│   ├── 01_EDA.ipynb                 # Exploratory data analysis
│   ├── 02_feature_engineering.ipynb # Alpha and momentum feature extraction
│   ├── 03_XGBoost_Stock_Predictor.ipynb # Machine learning model training
│   ├── 04_portfolio_construction.ipynb  # Portfolio optimization & asset allocation
│   ├── 05_Risk_Assessment_Engine.ipynb # Value-at-Risk (VaR) & CVaR modeling
│   ├── 06_Investment_Recommendation_Engine.ipynb # Decision matrices & ranking rules
│   ├── 07_Historical_Intelligence_Engine.ipynb   # Long-term backtesting
│   ├── 08_Market_Intelligence_Engine.ipynb       # Regime detection models
│   ├── 09_Recommendation_Evolution_Engine.ipynb  # Transition and upgrade trackers
│   ├── 10_Anomaly_Intelligence_Engine.ipynb      # Volatility & outlier tracking
│   └── 11_Master_Intelligence_Pipeline.ipynb     # Orchestrator combining all engines
│
├── anomaly_intelligence_module.py   # Anomaly engine views & analysis workstation
├── explainability_center_module.py  # SHAP analysis and local/global explainability dashboard
├── recommendation_evolution_module.py # Recommendation rating transition visualizer
└── app.py                           # Multi-page main application entrypoint
```

---

## ⚙️ Setup & Installation

### 1. Prerequisites
Ensure you have **Python 3.10+** installed.

### 2. Clone and Configure Workspace
```bash
git clone https://github.com/hardik2516/INVESTIQ.git
cd INVESTIQ
```

### 3. Create a Virtual Environment & Install Dependencies
Initialize a virtual environment to keep dependencies clean:
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

Install the required packages (Streamlit, Plotly, Pandas, NumPy, XGBoost, Scikit-Learn, SHAP, PyArrow/FastParquet for parquet files):
```bash
pip install streamlit pandas numpy plotly xgboost scikit-learn shap pyarrow
```

---

## 🚀 Running the Platform

To launch the InvestIQ Command Console, run the Streamlit application from the root directory:

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser to explore the dashboard.

---

## 📊 Pipeline Overview (Notebook Workflow)

The system works through an automated 11-stage pipeline defined in the `notebooks/` directory:
1. **01–02: Feature Engineering**: Processes daily price feeds, extracting technical indicators (RSI, MACD, Bollinger Bands) and alpha features.
2. **03: XGBoost Modeling**: Trains classification models (probability of positive movement) and regression models (annualized returns).
3. **04–05: Portfolio Optimization & Risk**: Runs Markowitz Mean-Variance optimization to form Conservative, Balanced, and Aggressive portfolios; computes VaR & CVaR.
4. **06–08: Intelligence Extraction**: Scores equities, flags anomalies, and detects global market regimes.
5. **09–11: Pipeline Consolidation**: Aggregates output files into the `data/processed/` folder for immediate consumption by the Streamlit frontend.

---

## 📝 License

This project is licensed under the [MIT License](LICENSE). Developed by [Hardik Gautam](https://github.com/hardik2516).
