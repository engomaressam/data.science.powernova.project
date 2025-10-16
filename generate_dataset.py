"""
Generate synthetic smart energy consumption dataset for PowerNova capstone project
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

# Configuration
n_users = 1000
days_per_user = 30

# Generate user IDs
user_ids = np.repeat(range(1, n_users + 1), days_per_user)

# Generate dates
dates = []
for user in range(1, n_users + 1):
    start_date = datetime(2024, 1, 1) + timedelta(days=np.random.randint(0, 60))
    user_dates = [start_date + timedelta(days=i) for i in range(days_per_user)]
    dates.extend(user_dates)

# Extract temporal features
months = [d.strftime('%b') for d in dates]
days_of_week = [d.strftime('%a') for d in dates]

# Generate static household features
regions = np.random.choice(['North', 'South', 'East', 'West'], n_users)
home_sizes = np.random.normal(150, 40, n_users).clip(50, 300)
num_occupants = np.random.randint(1, 6, n_users)
num_children = np.random.binomial(num_occupants, 0.3, n_users)
device_count = np.random.randint(5, 30, n_users)
has_solar = np.random.choice([0, 1], n_users, p=[0.7, 0.3])
energy_contract = np.random.choice(['fixed', 'variable', 'green'], n_users, p=[0.4, 0.4, 0.2])

# Expand to daily records
regions_expanded = np.repeat(regions, days_per_user)
home_sizes_expanded = np.repeat(home_sizes, days_per_user)
num_occupants_expanded = np.repeat(num_occupants, days_per_user)
num_children_expanded = np.repeat(num_children, days_per_user)
device_count_expanded = np.repeat(device_count, days_per_user)
has_solar_expanded = np.repeat(has_solar, days_per_user)
energy_contract_expanded = np.repeat(energy_contract, days_per_user)

# Generate daily varying features
temperature_out = np.random.normal(20, 8, len(user_ids))
humidity_out = np.random.uniform(30, 80, len(user_ids))
work_from_home_days = np.random.randint(0, 8, len(user_ids))

# Generate base energy consumption with complex patterns
base_consumption = (
    50 +  # Base load
    home_sizes_expanded * 0.3 +  # Size effect
    num_occupants_expanded * 15 +  # Occupancy effect
    device_count_expanded * 2 +  # Device effect
    (temperature_out - 20) * 2 +  # Temperature effect
    work_from_home_days * 5 +  # Work from home effect
    np.random.normal(0, 15, len(user_ids))  # Random noise
)

# Seasonal effects
month_effects = {
    'Jan': 1.3, 'Feb': 1.25, 'Mar': 1.1, 'Apr': 0.95, 'May': 0.9, 'Jun': 1.0,
    'Jul': 1.2, 'Aug': 1.25, 'Sep': 1.0, 'Oct': 0.95, 'Nov': 1.15, 'Dec': 1.3
}
seasonal_multiplier = np.array([month_effects[m] for m in months])
base_consumption *= seasonal_multiplier

# Solar panel reduction
base_consumption *= (1 - has_solar_expanded * 0.2)

# Ensure positive values
energy_consumption = np.clip(base_consumption, 10, 500)

# Calculate average daily usage per user
avg_daily_usage = np.zeros(len(user_ids))
for user in range(1, n_users + 1):
    user_mask = user_ids == user
    user_avg = energy_consumption[user_mask].mean()
    avg_daily_usage[user_mask] = user_avg

# Create DataFrame
df = pd.DataFrame({
    'user_id': user_ids,
    'date': dates,
    'month': months,
    'day_of_week': days_of_week,
    'region': regions_expanded,
    'home_size': home_sizes_expanded.round(1),
    'num_occupants': num_occupants_expanded,
    'num_children': num_children_expanded,
    'device_count': device_count_expanded,
    'has_solar': has_solar_expanded,
    'energy_contract': energy_contract_expanded,
    'temperature_out': temperature_out.round(1),
    'humidity_out': humidity_out.round(1),
    'work_from_home_days': work_from_home_days,
    'energy_consumption': energy_consumption.round(2),
    'avg_daily_usage': avg_daily_usage.round(2)
})

# Save to CSV
df.to_csv('smart_energy_data_v2.csv', index=False)
print(f"Dataset created: {len(df)} records")
print(f"Users: {n_users}, Days per user: {days_per_user}")
print("\nFirst few rows:")
print(df.head())
print("\nDataset info:")
print(df.info())
print("\nBasic statistics:")
print(df.describe())
