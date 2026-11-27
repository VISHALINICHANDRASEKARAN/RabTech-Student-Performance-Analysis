import pandas as pd

# Create synthetic student data
data = {
    "studytime": [1, 2, 3, 4, 2],
    "G3": [10, 12, 15, 18, 14]
}

df = pd.DataFrame(data)

print("Synthetic Dataset:")
print(df)

# Test 1: Check missing values
assert df.isnull().sum().sum() == 0

# Test 2: Check studytime values
assert df["studytime"].isin([1, 2, 3, 4]).all()

# Test 3: Check grade range
assert df["G3"].between(0, 20).all()

print("\nAll synthetic data tests passed successfully!")