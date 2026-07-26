import pandas as pd

# Load the master dataset
df = pd.read_csv("data/master_questions.csv")

print("=" * 60)
print("DATA CLEANING PROCESS")
print("=" * 60)

# Dataset information
print("\nDataset Shape:", df.shape)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
before = len(df)
df = df.drop_duplicates()
after = len(df)

print(f"\nDuplicate Rows Removed: {before - after}")

# Remove rows with missing values
df = df.dropna()

print("\nDataset Shape After Cleaning:", df.shape)

# Remove extra spaces
for column in df.select_dtypes(include=["object", "string"]).columns:
    df[column] = df[column].str.strip()

# Convert text columns to lowercase
for column in df.select_dtypes(include=["object", "string"]).columns:
    df[column] = df[column].str.lower()

# -----------------------------
# Create Difficulty Category
# -----------------------------
def get_difficulty(score):
    score = int(score)

    if score <= 40:
        return "easy"
    elif score <= 70:
        return "medium"
    else:
        return "hard"

df["Difficulty"] = df["difficulty_level"].apply(get_difficulty)

print("\nDifficulty Categories:")
print(df["Difficulty"].value_counts())

# ===============================
# SAVE THE CLEANED DATASET
# ===============================
df.to_csv("data/cleaned_questions.csv", index=False)

print("\nCleaned dataset saved successfully!")