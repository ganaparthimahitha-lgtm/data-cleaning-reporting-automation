import pandas as pd

# Load dataset
df = pd.read_csv('data/sales_data.csv')

print("Original Data Shape:", df.shape)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Fill missing values
df.fillna(0, inplace=True)

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("Cleaned Data Shape:", df.shape)

# Save cleaned dataset
df.to_csv('data/cleaned_sales_data.csv', index=False)

print("Data cleaning completed successfully!")