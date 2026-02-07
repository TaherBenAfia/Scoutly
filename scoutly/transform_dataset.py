import pandas as pd

# Read the current dataset
df = pd.read_csv("cleaned_df.csv")

# Create a new dataframe with renamed columns
df_transformed = df.copy()

# Rename columns to match views.py expectations
df_transformed = df_transformed.rename(
    columns={
        "short_name": "player_name",
        "current_club": "2025_team_name",
        "main_position": "2025_position",
        "goals": "2025_goals",
        "assists": "2025_assists",
    }
)

# Fill NaN values for position and goals/assists with 0 or 'Unknown'
df_transformed["2025_position"] = df_transformed["2025_position"].fillna("Unknown")
df_transformed["2025_goals"] = df_transformed["2025_goals"].fillna(0).astype(int)
df_transformed["2025_assists"] = df_transformed["2025_assists"].fillna(0).astype(int)
df_transformed["2025_team_name"] = df_transformed["2025_team_name"].fillna(
    "Unknown Club"
)

# Keep only the essential columns for the analytics view
essential_columns = [
    "player_name",
    "2025_position",
    "2025_goals",
    "2025_assists",
    "2025_team_name",
    "age",
    "height",
    "league",
    "position",
    "country",
]

df_final = df_transformed[essential_columns]

# Save the transformed dataset
df_final.to_csv("cleaned_df.csv", index=False)

print("Dataset successfully transformed!")
print("\nNew columns:")
print(df_final.columns.tolist())
print("\nFirst few rows:")
print(df_final.head())
print("\nColumn data types:")
print(df_final.dtypes)
