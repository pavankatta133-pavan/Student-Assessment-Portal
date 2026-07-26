import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_questions.csv")

print("=" * 60)
print("STUDENT ASSESSMENT PORTAL")
print("AI QUESTION RECOMMENDATION SYSTEM")
print("=" * 60)

# Show available domains
print("\nAvailable Domains:")
print(df["Domain"].unique())

domain = input("\nEnter Domain: ").strip().lower()

# Show available difficulty categories
print("\nAvailable Difficulty Categories:")
print(df["Difficulty"].unique())

difficulty = input("\nEnter Difficulty (easy/medium/hard): ").strip().lower()

# Number of questions
num_questions = int(input("\nEnter Number of Questions: "))

# Filter dataset
filtered = df[
    (df["Domain"] == domain) &
    (df["Difficulty"] == difficulty)
]

print(f"\nMatching Questions Found: {len(filtered)}")

if filtered.empty:
    print("No questions found!")
else:
    selected = filtered.sample(
        n=min(num_questions, len(filtered)),
        random_state=42
    )

    print("\nSelected Questions")
    print("=" * 60)

    for i, row in enumerate(selected.itertuples(index=False), start=1):
        print(f"\nQuestion {i}")
        print(row.question_text)
        print(f"A. {row.option_a}")
        print(f"B. {row.option_b}")
        print(f"C. {row.option_c}")
        print(f"D. {row.option_d}")

    # Save recommended questions
    selected.to_csv(
        "data/recommended_questions.csv",
        index=False
    )

    print("\nrecommended_questions.csv created successfully!")