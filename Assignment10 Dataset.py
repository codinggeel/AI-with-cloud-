import pandas as pd

# Sample dataset
data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Marks": [85, 90, None, 70, 95],
    "Hours": [5, 6, 7, 4, 8]
}

df = pd.DataFrame(data)

# Display top rows
print("Top Rows:")
print(df.head())

# Find column with highest average value
print("\nHighest Average Column:")
print(df.mean(numeric_only=True).idxmax())

# Count missing values
print("\nMissing Values:")
print(df.isnull().sum())