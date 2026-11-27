import pandas as pd
from pathlib import Path

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load dataset
DATA_PATH = PROJECT_DIR / "data" / "raw" / "student-mat.csv"

df = pd.read_csv(DATA_PATH, sep=";")

print("Original dataset shape:", df.shape)

# Step 1: Check missing values
print("\nMissing values:")
print(df.isnull().sum().sum())

# Step 2: Remove duplicate records
df = df.drop_duplicates()

# Step 3: Remove missing values in required columns
df = df.dropna(subset=["studytime", "G3"])

# Step 4: Keep valid study-time categories (1 to 4)
df = df[df["studytime"].isin([1, 2, 3, 4])]

# Step 5: Keep valid final grades (0 to 20)
df = df[df["G3"].between(0, 20)]

print("\nCleaned dataset shape:", df.shape)

# Save cleaned dataset
OUTPUT_PATH = PROJECT_DIR / "data" / "processed" / "cleaned_student_data.csv"

df.to_csv(OUTPUT_PATH, index=False)

print("\nCleaned dataset saved successfully!")
print("Output file:", OUTPUT_PATH)
from scipy.stats import spearmanr, kruskal

# Step 6: Spearman Rank Correlation
correlation, p_value = spearmanr(df["studytime"], df["G3"])

print("\n--- Spearman Correlation Analysis ---")
print("Correlation coefficient:", correlation)
print("P-value:", p_value)

if p_value < 0.05:
    print("Result: Significant relationship found.")
else:
    print("Result: No significant relationship found.")

# Step 7: Kruskal-Wallis Test
groups = [
    df[df["studytime"] == category]["G3"]
    for category in [1, 2, 3, 4]
]

statistic, kruskal_p = kruskal(*groups)

print("\n--- Kruskal-Wallis Test ---")
print("Test statistic:", statistic)
print("P-value:", kruskal_p)

if kruskal_p < 0.05:
    print("Result: Significant difference between study-time groups.")
else:
    print("Result: No significant difference between study-time groups.")

    import matplotlib.pyplot as plt
import seaborn as sns

# Step 8: Study time vs final grades

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="studytime", y="G3")

plt.title("Study Time vs Final Examination Grades")
plt.xlabel("Weekly Study Time Category")
plt.ylabel("Final Grade (0-20)")

plt.savefig(
    PROJECT_DIR / "reports" / "studytime_vs_grades.png"
)

plt.show()

print("\nGraph saved successfully!")