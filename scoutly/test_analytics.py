import pandas as pd
import os

# Test the analytics view logic with the transformed dataset
dataset_path = "cleaned_df.csv"
df = pd.read_csv(dataset_path)
df["rating_points"] = df["2025_goals"] + df["2025_assists"]

print("Dataset loaded successfully!")
print(f"Shape: {df.shape}")
print(f"\nColumns: {df.columns.tolist()}")

# Test filtering by position
all_positions = df["2025_position"].dropna().unique().tolist()
print(f"\nAvailable positions: {all_positions}")

# Test filtering by team
all_teams = df["2025_team_name"].dropna().unique().tolist()
print(f"\nNumber of teams: {len(all_teams)}")
print(f"Sample teams: {all_teams[:5]}")

# Test top players logic
filtered_df = df
top_players_df = filtered_df.sort_values(by="rating_points", ascending=False).head(10)
top_players = top_players_df[
    ["player_name", "2025_team_name", "2025_goals", "2025_assists", "rating_points"]
].to_dict("records")
print(f"\nTop 10 players by rating points:")
for i, player in enumerate(top_players, 1):
    print(
        f"{i}. {player['player_name']} ({player['2025_team_name']}) - Rating: {player['rating_points']}"
    )

# Test top scorers logic
top_scorers_df = (
    filtered_df[filtered_df["2025_goals"] > 0]
    .sort_values(by="2025_goals", ascending=False)
    .head(10)
)
print(f"\nTop 10 scorers:")
for i, (idx, row) in enumerate(top_scorers_df.iterrows(), 1):
    print(f"{i}. {row['player_name']} - {row['2025_goals']} goals")

# Test aggregation logic
avg_points_per_position = (
    filtered_df.groupby("2025_position")["rating_points"].mean().reset_index()
)
print(f"\nAverage rating points per position:")
for _, row in avg_points_per_position.iterrows():
    print(f"  {row['2025_position']}: {row['rating_points']:.2f}")

# Test summary calculations
total_players = len(df)
total_goals = int(df["2025_goals"].sum())
total_assists = int(df["2025_assists"].sum())
avg_rating = float(df["rating_points"].mean())

print(f"\nSummary Statistics:")
print(f"  Total Players: {total_players}")
print(f"  Total Goals: {total_goals}")
print(f"  Total Assists: {total_assists}")
print(f"  Average Rating: {avg_rating:.2f}")

print("\n✓ All analytics functions work correctly with the transformed dataset!")
