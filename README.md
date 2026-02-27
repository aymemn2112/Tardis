
# TARDIS - Train Delay Predictor

**Predicting the Unpredictable** | A data science project for the SNCF Data Analysis Service

---

## Project Description

TARDIS (Train Arrival and Real-time Delay Information System) is a data analysis project that analyzes historical train delay data from the French national railway system (SNCF). The project aims to:

- Clean and preprocess historical train delay data
- Uncover hidden patterns and trends in train delays
- Build a predictive model to forecast delay duration
- Present insights through an interactive Streamlit dashboard

---

## Project Files

| File | Description |
|------|-------------|
| `requirements.txt`| Project dependencies|
| `data/project_dataset.csv`| Original raw dataset|
| `tardis_eda.ipynb`| Data cleaning, exploration, and feature engineering|
| `cleaned_dataset.csv`| Processed dataset (output from EDA)|
| `tardis_model.ipynb`| Model training and evaluation|
| `model.joblib`| Trained machine learning model|
| `label_encoders.joblib`| Encoders for categorical variables|
| `feature_names.joblib`| Feature names for prediction|
| `tardis_dashboard.py`| Interactive Streamlit dashboard|
| `README.md`| This file|
| `delay_distribution.png`| Delay distribution chart|
| `delay_by_service.png`| Delay by service type chart|
| `delay_by_season.png`| Delay by season chart|
| `top_delayed_stations.png`| Top delayed stations chart|
| `.gitignore`| Git ignore file|
| `bonus/`| Bonus notebooks for JSON, Excel, and SQL processing|

---

## Bonus Features

The `bonus/` folder contains additional notebooks for processing different data formats:

| File | Description |
|------|-------------|
| `bonus/bonus_json.ipynb` | Process JSON data files |
| `bonus/bonus_excel.ipynb` | Process Excel data files |
| `bonus/bonus_sql.ipynb` | Process SQLite database files |
| `bonus/main.py` | Main script to run the appropriate notebook based on input file |

### Running Bonus Processing

```bash
# Process JSON file
python bonus/main.py data/project_dataset.json

# Process Excel file
python bonus/main.py data/project_dataset.xlsx

# Process SQLite database
python bonus/main.py data/project_dataset.db
```

---

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   ```
   
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

---

## Usage

### Running the Dashboard

```bash
streamlit run tardis_dashboard.py
```

The dashboard will open in your browser at `http://localhost:8501`.

### Opening Jupyter Notebooks

```bash
jupyter notebook
```

Then open:
- `tardis_eda.ipynb` - Data exploration and visualizations
- `tardis_model.ipynb` - Model training details

---

## Dashboard Features

The Streamlit dashboard includes:

### Summary Statistic Panel (SSP)
- Total number of trips
- Average delay (minutes)
- Median delay (minutes)
- Max delay (minutes)
- Standard deviation
- Punctuality rate (%)

### Delay Distribution Visualisation (DDV)
- Interactive histogram showing delay patterns
- Mean and median indicators

### Interactive Elements
- **Filters** - By departure station, service type, and season
- **Tabs** - Navigate between Delay Analysis, Station Analysis, and Prediction

### Visualizations
- Delay distribution histogram
- Delay by service type (bar chart)
- Delay by season (bar chart)
- Station vs Season heatmap
- Top delayed stations
- Correlation matrix

### Prediction Interface
- Input journey parameters (service, stations, duration, date)
- Predict delay with recommendations

---

### Model Features

1. Service (National/International)
2. Departure station
3. Arrival station
4. Journey duration (minutes)
5. Number of scheduled circulations
6. Number of cancelled trains
7. Year
8. Month
9. Season

---

## Results Summary

| Metric | Value |
|--------|-------|
| Original Records | 12,070 |
| After Cleaning | 11,415 |
| Average Delay | 6.16 min |
| Punctuality Rate | 44.5% |
| Best Model R² | 42.0% |

---

## Model Performance

The project includes 6 models with hyperparameter tuning:

- **Baseline** (Mean prediction)
- **Linear Regression**
- **Random Forest**
- **Gradient Boosting**
- **XGBoost**
- **LightGBM**
- **Tuned Gradient Boosting** (with RandomizedSearchCV)

Best model: Tuned Gradient Boosting with hyperparameter tuning
- **RMSE**: 3.36 minutes
- **MAE**: 1.97 minutes
- **R²**: 42.0%

---

## Technologies Used

- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Static plotting
- **seaborn** - Statistical graphics
- **scikit-learn** - Machine learning
- **xgboost** - XGBoost regressor
- **lightgbm** - LightGBM regressor
- **streamlit** - Web application framework
- **joblib** - Model serialization
- **jupyter** - Interactive notebooks
- **ruff** - Code formatter

---

*Predicting the Unpredictable*
