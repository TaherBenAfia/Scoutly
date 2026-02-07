import pandas as pd
import statsmodels.api as sm
import numpy as np
from uuid import uuid4


# Define function to map positions
def map_position(pos):
    mapping = {"G": "Goalkeeper", "D": "Defender", "F": "Forward", "M": "Midfielder"}
    return mapping.get(pos, pos)


# Define common columns for alignment
common_cols = [
    "short_name",
    "position",
    "appearances",
    "goals",
    "assists",
    "yellow",
    "red",
    "minutes_played",
]

# Load cleaned_df (training data)
cleaned_df = pd.read_csv("cleaned_df.csv", on_bad_lines="skip")

# Preprocess cleaned_df
for col in common_cols[2:] + ["latest_market_value"]:
    cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors="coerce")
cleaned_df = cleaned_df.dropna(subset=common_cols + ["latest_market_value"])

# Prepare training data
train_df = cleaned_df[common_cols + ["latest_market_value"]].copy()
train_df["position"] = train_df["position"].apply(map_position)
train_temp = train_df.drop(["short_name", "latest_market_value"], axis=1)
train_encoded = pd.get_dummies(
    train_temp, columns=["position"], prefix="pos", dtype=float
)
X_train = train_encoded.astype(float)
y_train = np.log1p(train_df["latest_market_value"])  # Log transform to handle skewness
X_train_sm = sm.add_constant(X_train, has_constant="add")
model = sm.OLS(y_train, X_train_sm).fit()


# Function to predict market values
def predict_mv(df, model, train_cols):
    pred_df = df[common_cols].copy().fillna(0)
    pred_temp = pred_df.drop("short_name", axis=1)
    pred_encoded = pd.get_dummies(
        pred_temp, columns=["position"], prefix="pos", dtype=float
    )
    pred_encoded = pred_encoded.reindex(columns=train_cols, fill_value=0)
    X_pred = pred_encoded.astype(float)
    X_pred_sm = sm.add_constant(X_pred, has_constant="add")
    log_pred = model.predict(X_pred_sm)
    pred = np.expm1(log_pred)  # Inverse log transform
    return np.maximum(pred, 0)  # Clip negative predictions to 0


# List of datasets
datasets = {
    "goalkeepers": "datasets/aggregated_G_goalkeepers_with_value.csv",
    "defenders": "datasets/aggregated_D_defenders_with_value.csv",
    "forwards": "datasets/aggregated_F_forwards_with_value.csv",
    "midfielders": "datasets/aggregated_M_midfielders_with_value.csv",
}

# Process each dataset
for name, file_path in datasets.items():
    # Load dataset
    df = pd.read_csv(file_path, on_bad_lines="skip")
    df_copy = df.copy()

    # Rename columns to align with cleaned_df
    df_copy = df_copy.rename(
        columns={
            "player_name": "short_name",
            "minutesPlayed": "minutes_played",
            "yellow_cards": "yellow",
            "red_cards": "red",
            "goalAssist": "assists",
        }
    )

    # Map position and ensure all common columns exist
    df_copy["position"] = df_copy["position"].apply(map_position)
    for col in common_cols[2:]:  # Skip short_name and position
        if col not in df_copy.columns:
            df_copy[col] = 0
    df_copy = df_copy.fillna(0)

    # Predict market values
    df_copy["predicted_market_value"] = predict_mv(
        df_copy, model, train_encoded.columns
    )

    # Save updated dataset to CSV within xaiArtifact tag
    artifact_id = str(uuid4())
    output_file = f"updated_{name}_with_value.csv"
    df_copy.to_csv(output_file, index=False)
