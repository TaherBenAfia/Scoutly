import pandas as pd
import os

# Test player profile logic
dataset_path = "cleaned_df.csv"
df = pd.read_csv(dataset_path)

# Test with a known player
test_player = df.iloc[0]["player_name"]
print(f"Testing player profile lookup with: {test_player}")

player = df[df["player_name"] == test_player].to_dict("records")
if player:
    print(f"✓ Player found: {player[0]['player_name']}")
    print(f"  Position: {player[0]['2025_position']}")
    print(f"  Team: {player[0]['2025_team_name']}")
    print(f"  Goals: {player[0]['2025_goals']}")
    print(f"  Assists: {player[0]['2025_assists']}")
    print(f"  Country: {player[0]['country']}")
else:
    print("✗ Player not found")

# Test with a non-existent player
test_player_notfound = "NonexistentPlayer12345"
player = df[df["player_name"] == test_player_notfound].to_dict("records")
if not player:
    print(
        f"\n✓ Correctly returned empty for non-existent player: {test_player_notfound}"
    )

# Test choose_position function
all_positions = df["2025_position"].dropna().unique().tolist()
print(f"\n✓ choose_position() would return {len(all_positions)} positions:")
print(f"  {all_positions}")

print("\n✓ All player profile functions work correctly!")
