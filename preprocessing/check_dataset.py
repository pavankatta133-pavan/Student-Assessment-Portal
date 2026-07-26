import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_questions.csv")

# Display column names
print("Columns:")
print(df.columns)

# Display difficulty category counts
print("\nDifficulty Counts:")
print(df["Difficulty"].value_counts())

# Display sample data
print("\nSample Data:")
print(df[["Domain", "difficulty_level", "Difficulty"]].head(20))