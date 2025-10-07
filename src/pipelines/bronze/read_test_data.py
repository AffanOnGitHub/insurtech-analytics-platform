"""Simple pipeline to read test data"""
import pandas as pd
import os

# Build path to data file
data_path = os.path.join('..', '..', '..', 'data', 'sample', 'test_policies.csv')

# Read the data
df = pd.read_csv(data_path)

print("📊 Data Pipeline Test")
print("-" * 40)
print(f"Records found: {len(df)}")
print(f"Columns: {list(df.columns)}")
print("\nFirst 3 records:")
print(df.head(3))
print("\n✅ Pipeline executed successfully!")
