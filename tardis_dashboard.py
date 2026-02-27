import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from sklearn.preprocessing import OrdinalEncoder

# On stock le model et le cleaned_dataset dans des variables
DATA_PATH = "cleaned_dataset.csv"
MODEL_PATH = "model.joblib"

# Load le dataFrame
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    return df

# Load model
@st.cache_resource
def load_model(path: str):
    return joblib.load(path)


# La fonction prend en paramètre le dataFrame clean
# Elle renvoie la cologne du Retard moyen de tous les trains à l'arrivée, le nombre de voyage total et le pourcentage de retard moyen à l'arrivée
def compute_summary_metrics(df: pd.DataFrame) -> dict[str, float | int]:
    avg_delay = df["Retard moyen de tous les trains à l'arrivée"].mean()
    total_trips = len(df)
    punctuality_rate = (
        df["Retard moyen de tous les trains à l'arrivée"] <= 5
    ).mean() * 100

    return {
        "Average Delay (min)": round(avg_delay, 2),
        "Total Trips": total_trips,
        "Punctuality Rate (%)": round(punctuality_rate, 2),
    }


# La fonction prend en paramètre notre dataFrame clean
# Elle renvoie le graphique du retard moyen de tous les trains à l'arrivée
def plot_delay_distribution(df: pd.DataFrame):
    fig, ax = plt.subplots()
    ax.hist(
        df["Retard moyen de tous les trains à l'arrivée"],
        bins=30,
        color="skyblue",
        edgecolor="black",
    )
    ax.set_xlabel("Delay (minutes)")
    ax.set_ylabel("Frequency")
    ax.set_xlim(left=0)
    ax.set_title("Delay Distribution")
    return fig


# La Fonction prend en paramètre le dataFrame clean
# Elle renvoie un graphique des retards moyens en fonction de la saison
def plot_delay_by_season(df: pd.DataFrame):
    fig, ax = plt.subplots()
    df["Date"] = pd.to_datetime(df["Date"])
    def get_season(month):
        if month in [12, 1, 2]:
            return "Hiver"
        elif month in [3, 4, 5]:
            return "Printemps"
        elif month in [6, 7, 8]:
            return "Été"
        else:
            return "Automne"

    df["Saison"] = df["Date"].dt.month.apply(get_season)
    season_delays = (
        df.groupby("Saison")["Retard moyen de tous les trains à l'arrivée"]
        .mean()
        .reindex(["Hiver", "Printemps", "Été", "Automne"])  # ordre logique
    )
    ax.bar(season_delays.index, season_delays.values)
    ax.set_xlabel("Saison")
    ax.set_ylabel("Retard moyen (min)")
    ax.set_title("Retard moyen des trains par saison")
    return fig

# La fonction prend en paramètre notre dataFrame clean
# La fonction retourne le graphique des retard moyen d'une gare en fonction du mois
def plot_monthly_delay(df: pd.DataFrame):
    if "Date" not in df.columns:
        return None

    df = df.copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    monthly_delay = df.groupby(df["Date"].dt.month)[
        "Retard moyen de tous les trains à l'arrivée"
    ].mean()

    fig, ax = plt.subplots()
    ax.plot(monthly_delay.index, monthly_delay.values)
    ax.set_xlabel("Month")
    ax.set_ylabel("Average Delay (min)")
    ax.set_title("Average Delay per Month")
    return fig


# La fonction prend en paramètre notre model et notre dataFrame clean
# La fonction parcourt les données et en fonction de notre model et notre dataFrame.
# La fonction renvoie une prédiction du retard du train possible entre 2 lieux
def prediction_interface(model, df: pd.DataFrame) -> None:
    st.subheader("Predict Train Delay")

    required_features = model.feature_names_in_
    input_data = {}
    categorical_features = [f for f in required_features if df[f].dtype == "object"]

    encoders = {}
    for col in categorical_features:
        encoders[col] = OrdinalEncoder()
        encoders[col].fit(df[[col]])

    for feature in required_features:
        if feature in df.columns:
            if feature in categorical_features:
                value = st.selectbox(
                    f"{feature}", sorted(df[feature].dropna().unique())
                )

                input_data[feature] = encoders[feature].transform(
                    pd.DataFrame({feature: [value]})
                )[0, 0]
            else:
                value = st.number_input(f"{feature}", value=float(df[feature].mean()))
                input_data[feature] = value

    if st.button("Predict Delay"):
        input_df = pd.DataFrame([input_data])
        try:
            prediction = model.predict(input_df)[0]
            st.success(f"Estimated Delay: {round(prediction, 2)} minutes")
        except Exception as e:
            st.error(f"Prediction failed: {e}")


# La fonction main reprend les fonction précédente pour chargé et affiché les donnée
def main() -> None:
    st.set_page_config(page_title="TARDIS Dashboard", layout="wide")
    st.title("TARDIS - Train Delay Prediction Dashboard")

    df = load_data(DATA_PATH)
    model = load_model(MODEL_PATH)

    st.sidebar.header("Filters")
    selected_station = st.sidebar.selectbox(
        "Filter by Departure Station", ["All"] + sorted(df["Gare de départ"].unique())
    )

    if selected_station != "All":
        df = df[df["Gare de départ"] == selected_station]

    st.subheader("Summary Statistics")
    metrics = compute_summary_metrics(df)

    col1, col2, col3 = st.columns(3)
    col1.metric("Average Delay (min)", metrics["Average Delay (min)"])
    col2.metric("Total Trips", metrics["Total Trips"])
    col3.metric("Punctuality Rate (%)", metrics["Punctuality Rate (%)"])

    st.subheader("Delay Analysis")

    col1, col2, col3 = st.columns(3)

    fig1 = plot_delay_distribution(df)
    fig2 = plot_delay_by_season(df)
    fig3 = plot_monthly_delay(df)

    col1.pyplot(fig1)
    col2.pyplot(fig2)

    if fig3:
        col3.pyplot(fig3)
    else:
        col3.info("No 'Date' column found for monthly analysis.")

    prediction_interface(model, df)


if __name__ == "__main__":
    main()
