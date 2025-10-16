import pandas as pd
import numpy as np

# Load the actual PowerNova dataset
df = pd.read_csv('data/smart_energy_data_v2.csv')

print("=" * 80)
print("ACTUAL POWERNOVA DATASET EXPLORATION")
print("=" * 80)

print(f"\nDataset Shape: {df.shape}")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

print("\n" + "=" * 80)
print("COLUMN NAMES:")
print("=" * 80)
for i, col in enumerate(df.columns, 1):
    print(f"{i:2d}. {col}")

print("\n" + "=" * 80)
print("DATA TYPES:")
print("=" * 80)
print(df.dtypes)

print("\n" + "=" * 80)
print("MISSING VALUES:")
print("=" * 80)
print(df.isnull().sum())

print("\n" + "=" * 80)
print("BASIC STATISTICS:")
print("=" * 80)
print(df.describe())

print("\n" + "=" * 80)
print("SAMPLE DATA (First 10 rows):")
print("=" * 80)
print(df.head(10))

print("\n" + "=" * 80)
print("CATEGORICAL FEATURES VALUE COUNTS:")
print("=" * 80)

categorical_cols = ['day_of_week', 'month', 'region', 'energy_contract', 'high_usage_flag', 'has_solar']
for col in categorical_cols:
    if col in df.columns:
        print(f"\n{col}:")
        print(df[col].value_counts())

print("\n" + "=" * 80)
print("KEY INSIGHTS:")
print("=" * 80)
print(f"Unique users: {df['user_id'].nunique()}")
print(f"Records per user: {df.shape[0] / df['user_id'].nunique():.1f} (average)")
print(f"High usage flag distribution: {df['high_usage_flag'].value_counts(normalize=True)}")
print(f"Solar panel adoption: {df['has_solar'].value_counts(normalize=True)}")
print(f"Energy consumption range: {df['energy_consumption'].min():.2f} - {df['energy_consumption'].max():.2f} kWh")
