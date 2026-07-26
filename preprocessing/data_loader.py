import os
import pandas as pd

# Folder containing all CSV files
DATA_FOLDER = "data"

# List of datasets
csv_files = [
    "AIML.csv",
    "Aptitude.csv",
    "DSA.csv",
    "DevOps.csv",
    "Data_Analyst.csv",
    "Full_Stack.csv"
]

# Empty list to store dataframes
all_dataframes = []

print("=" * 60)
print("STUDENT ASSESSMENT PORTAL")
print("Loading Question Datasets...")
print("=" * 60)

# Read each CSV file
for file in csv_files:

    file_path = os.path.join(DATA_FOLDER, file)

    print(f"\nReading: {file}")

    df = pd.read_csv(file_path)

    print("Rows :", df.shape[0])
    print("Columns :", df.shape[1])
    print("Column Names :", list(df.columns))

    # Add Domain column
    domain = file.replace(".csv", "")
    df["Domain"] = domain

    all_dataframes.append(df)

print("\nAll datasets loaded successfully.")

# Merge all datasets
master_df = pd.concat(all_dataframes, ignore_index=True)

print("\nMaster Dataset Created Successfully")
print("Total Rows :", master_df.shape[0])
print("Total Columns :", master_df.shape[1])

# Save merged dataset
master_df.to_csv("data/master_questions.csv", index=False)

print("\nmaster_questions.csv saved inside data folder.")