import pandas as pd

# Sample dataset
data = {
    "Name": ["Alice", "Bob", "Alice", None],
    "Marks": [85, 90, 85, 70]
}

df = pd.DataFrame(data)

# Handle missing values
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

# Standardize text (lowercase)
df["Name"] = df["Name"].str.lower()

print(df)