import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import OrdinalEncoder

# Set page configuration for Streamlit
st.set_page_config(page_title="TARDIS Dashboard", layout="wide", page_icon="")

# Define file paths for data and model
DATA_PATH = "cleaned_dataset.csv"
MODEL_PATH = "model.joblib"

# Data Loading Functions
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    """
    Load and cache the dataset from CSV file.
    
    Args:
        path: Path to the CSV file
        
    Returns:
        DataFrame with loaded data
    """
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    return df

@st.cache_resource
def load_model(path: str):
    """
    Load and cache the trained machine learning model.
    
    Args:
        path: Path to the model file (.joblib)
        
    Returns:
        Trained model object
    """
    return joblib.load(path)

# Metrics Calculation Functions
def compute_summary_metrics(df: pd.DataFrame) -> dict[str, float]:
    """
    Compute summary statistics for the delay data.
    
    Args:
        df: DataFrame containing train delay data
        
    Returns:
        Dictionary containing summary metrics
    """
    delay_col = "Retard moyen de tous les trains à l'arrivée"
    avg_delay = float(df[delay_col].mean())
    total_trips = len(df)
    punctuality_rate = float((df[delay_col] <= 5).mean() * 100)
    median_delay = float(df[delay_col].median())
    max_delay = float(df[delay_col].max())
    std_delay = float(df[delay_col].std())
    return {
        "Average Delay (min)": round(avg_delay, 2),
        "Median Delay (min)": round(median_delay, 2),
        "Max Delay (min)": round(max_delay, 2),
        "Std Dev (min)": round(std_delay, 2),
        "Total Trips": total_trips,
        "Punctuality Rate (%)": round(punctuality_rate, 2),
    }

# Visualization Functions
def plot_delay_distribution(df: pd.DataFrame) -> None:
    """
    Create a histogram showing the distribution of train delays.
    
    Args:
        df: DataFrame containing train delay data
    """
    delay_col = "Retard moyen de tous les trains à l'arrivée"
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(df[delay_col], bins=30, color="skyblue", edgecolor="black", alpha=0.7)
    mean_val = float(df[delay_col].mean())
    median_val = float(df[delay_col].median())
    ax.axvline(mean_val, color="red", linestyle="--", linewidth=2, label=f"Mean: {mean_val:.2f}")
    ax.axvline(median_val, color="green", linestyle="--", linewidth=2, label=f"Median: {median_val:.2f}")
    ax.set_xlabel("Delay (minutes)", fontsize=8)
    ax.set_ylabel("Frequency", fontsize=8)
    ax.set_title("Delay Distribution", fontsize=10, fontweight="bold")
    ax.legend(fontsize=7)
    st.pyplot(fig)

def plot_delay_by_service(df: pd.DataFrame) -> None:
    """
    Create a bar chart showing average delay by service type.
    
    Args:
        df: DataFrame containing train delay data
    """
    delay_col = "Retard moyen de tous les trains à l'arrivée"
    fig, ax = plt.subplots(figsize=(10, 5))
    service_delay = df.groupby("Service")[delay_col].mean().sort_values()
    colors = ["#2ecc71" if x <= 5 else "#f39c12" if x <= 10 else "#e74c3c" for x in service_delay.values]
    service_delay.plot(kind="bar", ax=ax, color=colors, edgecolor="black")
    ax.set_xlabel("Service Type", fontsize=8)
    ax.set_ylabel("Average Delay (minutes)", fontsize=8)
    ax.set_title("Average Delay by Service Type", fontsize=10, fontweight="bold")
    ax.tick_params(axis="x", rotation=45, labelsize=7)
    ax.tick_params(axis="y", labelsize=7)
    st.pyplot(fig)

def plot_delay_by_season(df: pd.DataFrame) -> None:
    """
    Create a bar chart showing average delay by season.
    
    Args:
        df: DataFrame containing train delay data
    """
    delay_col = "Retard moyen de tous les trains à l'arrivée"
    fig, ax = plt.subplots(figsize=(10, 5))
    season_order = ["Winter", "Spring", "Summer", "Autumn"]
    season_delay = df.groupby("Season")[delay_col].mean().reindex(season_order)
    colors = ["#3498db", "#2ecc71", "#f1c40f", "#e67e22"]
    season_delay.plot(kind="bar", ax=ax, color=colors, edgecolor="black")
    ax.set_xlabel("Season", fontsize=8)
    ax.set_ylabel("Average Delay (minutes)", fontsize=8)
    ax.set_title("Average Delay by Season", fontsize=10, fontweight="bold")
    ax.tick_params(axis="x", rotation=0, labelsize=7)
    ax.tick_params(axis="y", labelsize=7)
    st.pyplot(fig)

def plot_station_heatmap(df: pd.DataFrame) -> None:
    """
    Create a heatmap showing delay patterns across stations and seasons.
    
    Args:
        df: DataFrame containing train delay data
    """
    delay_col = "Retard moyen de tous les trains à l'arrivée"
    top_stations = df["Gare de départ"].value_counts().head(10).index
    df_top = df[df["Gare de départ"].isin(list(top_stations))]
    pivot = df_top.pivot_table(values=delay_col, index="Gare de départ", columns="Season", aggfunc="mean")
    season_order = ["Winter", "Spring", "Summer", "Autumn"]
    pivot = pivot.reindex(columns=season_order)
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlOrRd", ax=ax, cbar_kws={"label": "Avg Delay (min)"}, annot_kws={"size": 7})
    ax.set_title("Delay Heatmap: Top Stations by Season", fontsize=10, fontweight="bold")
    ax.tick_params(axis="x", labelsize=7)
    ax.tick_params(axis="y", labelsize=7)
    st.pyplot(fig)

def plot_correlation_matrix(df: pd.DataFrame) -> None:
    """
    Create a correlation matrix heatmap for numeric features.
    
    Args:
        df: DataFrame containing train delay data
    """
    delay_col = "Retard moyen de tous les trains à l'arrivée"
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    if delay_col in numeric_cols:
        numeric_cols.remove(delay_col)
    corr_cols = [delay_col] + numeric_cols[:8]
    corr_df = df[corr_cols].corr()
    corr_df.index = [s[:20] + "..." if len(s) > 20 else s for s in corr_df.index]
    corr_df.columns = [s[:20] + "..." if len(s) > 20 else s for s in corr_df.columns]
    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(corr_df, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax, 
                annot_kws={"size": 7}, linewidths=0.5, vmin=-1, vmax=1)
    ax.set_title("Correlation Matrix", fontsize=10, fontweight="bold")
    plt.xticks(rotation=45, ha="right", fontsize=7)
    plt.yticks(rotation=0, fontsize=7)
    st.pyplot(fig)

# Prediction Interface Functions
def prediction_interface(model, df: pd.DataFrame) -> None:
    """
    Create the prediction interface with input fields for journey parameters.
    
    Args:
        model: Trained machine learning model
        df: DataFrame containing training data for reference
    """
    st.subheader("Predict Train Delay")
    st.markdown("Enter journey details to predict expected delay:")

    required_features = model.feature_names_in_
    input_data = {}
    categorical_features = [f for f in required_features if df[f].dtype == "object"]

    encoders = {}
    for col in categorical_features:
        encoders[col] = OrdinalEncoder()
        encoders[col].fit(df[[col]])

    col1, col2 = st.columns(2)

    with col1:
        for feature in required_features[:5]:
            if feature in df.columns:
                if feature in categorical_features:
                    input_data[feature] = st.selectbox(
                        f"{feature}", sorted(df[feature].dropna().unique()), key=f"pred_{feature}"
                    )
                else:
                    input_data[feature] = st.number_input(
                        f"{feature}", value=float(df[feature].mean()), key=f"pred_{feature}"
                    )

    with col2:
        for feature in required_features[5:]:
            if feature in df.columns:
                if feature in categorical_features:
                    input_data[feature] = st.selectbox(
                        f"{feature}", sorted(df[feature].dropna().unique()), key=f"pred_{feature}"
                    )
                else:
                    input_data[feature] = st.number_input(
                        f"{feature}", value=float(df[feature].mean()), key=f"pred_{feature}"
                    )

    st.markdown("---")

    if st.button("Predict Delay", type="primary", use_container_width=True):
        encoded_data = {}
        for feature, value in input_data.items():
            if feature in categorical_features:
                encoded_data[feature] = encoders[feature].transform(
                    pd.DataFrame({feature: [value]})
                )[0, 0]
            else:
                encoded_data[feature] = value

        input_df = pd.DataFrame([encoded_data])
        try:
            prediction = model.predict(input_df)[0]

            col_res1, col_res2 = st.columns(2)
            with col_res1:
                st.metric("Predicted Delay", f"{round(prediction, 2)} min")
            with col_res2:
                if prediction <= 5:
                    st.success("Good - On time!")
                elif prediction <= 10:
                    st.warning("Moderate delay")
                else:
                    st.error("Significant delay expected")

            if prediction > 5:
                st.info("Tip: Consider an earlier train or alternative route to avoid delays.")
        except Exception as e:
            st.error(f"Prediction failed: {e}")

# Main Application
def main() -> None:
    """
    Main function to run the Streamlit dashboard application.
    """
    st.title("TARDIS - Train Delay Prediction Dashboard")
    st.markdown("### Predicting the Unpredictable")

    # Load data and model
    df = load_data(DATA_PATH)
    model = load_model(MODEL_PATH)

    # Sidebar filters
    st.sidebar.header("Filters")

    st.sidebar.subheader("Station Filter")
    selected_station = st.sidebar.selectbox(
        "Departure Station", ["All"] + sorted(df["Gare de départ"].unique().astype(str))
    )

    st.sidebar.subheader("Service Filter")
    selected_service = st.sidebar.selectbox(
        "Service Type", ["All"] + sorted(df["Service"].unique().astype(str))
    )

    st.sidebar.subheader("Season Filter")
    selected_season = st.sidebar.selectbox(
        "Season", ["All"] + sorted(df["Season"].unique())
    )

    st.sidebar.markdown("---")
    st.sidebar.subheader("About")
    st.sidebar.info("TARDIS: Predicting train delays.")

    # Apply filters to data
    filtered_df = df.copy()
    if selected_station != "All":
        filtered_df = filtered_df[filtered_df["Gare de départ"].astype(str) == selected_station]
    if selected_service != "All":
        filtered_df = filtered_df[filtered_df["Service"].astype(str) == selected_service]
    if selected_season != "All":
        filtered_df = filtered_df[filtered_df["Season"] == selected_season]

    # Check if filtered data exists
    if len(filtered_df) == 0:
        st.warning("No data matches the selected filters. Please adjust your selection.")
        return

    st.markdown("---")

    # Summary Statistic Panel (SSP)
    st.subheader("Summary Statistic Panel")
    metrics = compute_summary_metrics(filtered_df)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Trips", f"{metrics['Total Trips']:,}")
    col2.metric("Average Delay", f"{metrics['Average Delay (min)']} min")
    col3.metric("Median Delay", f"{metrics['Median Delay (min)']} min")
    col4.metric("Punctuality Rate", f"{metrics['Punctuality Rate (%)']}%")

    col5, col6 = st.columns(2)
    col5.metric("Max Delay", f"{metrics['Max Delay (min)']} min")
    col6.metric("Std Deviation", f"{metrics['Std Dev (min)']} min")

    st.markdown("---")

    # Tab navigation
    tab1, tab2, tab3 = st.tabs(["Delay Analysis", "Station Analysis", "Prediction"])

    # Tab 1: Delay Analysis
    with tab1:
        st.subheader("Delay Distribution Visualisation")
        plot_delay_distribution(filtered_df)

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("By Service Type")
            plot_delay_by_service(filtered_df)
        with col2:
            st.subheader("By Season")
            plot_delay_by_season(filtered_df)

        st.subheader("Correlation Analysis")
        plot_correlation_matrix(filtered_df)

    # Tab 2: Station Analysis
    with tab2:
        st.subheader("Station vs Season Heatmap")
        plot_station_heatmap(filtered_df)

        st.subheader("Top Delayed Stations")
        delay_col = "Retard moyen de tous les trains à l'arrivée"
        top_delayed = (
            filtered_df.groupby("Gare de départ")[delay_col].mean().sort_values(ascending=False).head(10)
        )
        fig, ax = plt.subplots(figsize=(10, 5))
        top_delayed.plot(kind="barh", ax=ax, color="coral", edgecolor="black")
        ax.set_xlabel("Average Delay (minutes)", fontsize=8)
        ax.set_ylabel("Station", fontsize=8)
        ax.set_title("Top 10 Stations with Highest Delays", fontsize=10, fontweight="bold")
        ax.tick_params(axis="x", labelsize=7)
        ax.tick_params(axis="y", labelsize=7)
        ax.invert_yaxis()
        st.pyplot(fig)

    # Tab 3: Prediction
    with tab3:
        prediction_interface(model, df)

    st.markdown("---")
    st.caption("TARDIS - Train Delay Prediction.")


if __name__ == "__main__":
    main()
