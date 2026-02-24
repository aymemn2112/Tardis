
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

---

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```
   
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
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

- **Summary Statistics Panel**
  - Total number of trips
  - Average delay (minutes)
  - Punctuality rate (%)

- **Delay Distribution Chart**
  - Interactive histogram showing delay patterns
  - Mean and median indicators

- **Service Type Analysis**
  - Compare National vs International services

- **Seasonal Analysis**
  - View delays by Winter, Spring, Summer, Autumn

- **Station Explorer**
  - Interactive filter by departure station
  - Station-specific metrics

- **Delay Prediction Interface**
  - Input journey parameters (service, stations, date)
  - Get predicted delay with recommendations

---

### Feature Importance

1. Journey duration
2. Number of scheduled circulations
3. Departure station
4. Number of cancellations
5. Year
6. Month
7. Season
8. Arrival station
9. Service type

---

## Results Summary

| Metric | Value |
|--------|-------|
| Original Records | XXX |
| After Cleaning | XXX |
| Average Delay | XXX |
| Punctuality Rate | XXX |
| Best Model R² | XXX |

To complete once done.
---

## Technologies Used

- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Static plotting
- **seaborn** - Statistical graphics
- **scikit-learn** - Machine learning
- **streamlit** - Web application framework
- **joblib** - Model serialization
- **jupyter** - Interactive notebooks
- **ruff** - Code formatter

---

*Predicting the Unpredictable*
