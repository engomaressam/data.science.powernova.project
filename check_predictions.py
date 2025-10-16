import pandas as pd
df = pd.read_csv('production_predictions.csv')
print("Columns in production_predictions.csv:")
print(df.columns.tolist())
print(f"\nShape: {df.shape}")
print("\nFirst few rows:")
print(df.head())
