import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from sklearn.preprocessing import OrdinalEncoder

DATA_PATH = "cleaned_dataset.csv"
MODEL_PATH = "model.joblib"


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    return df


@st.cache_resource
def load_model(path: str):
    return joblib.load(path)


def compute_summary_metrics(df: pd.DataFrame) -> dict[str, float]:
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


def plot_delay_distribution(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots()
    ax.hist(
        df["Retard moyen de tous les trains à l'arrivée"],
        bins=30,
        color="skyblue",
        edgecolor="black",
    )
    ax.set_xlabel("Delay (minutes)")
    ax.set_ylabel("Frequency")
    ax.set_title("Delay Distribution")
    st.pyplot(fig)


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
    plot_delay_distribution(df)

    prediction_interface(model, df)


if __name__ == "__main__":
    main()
