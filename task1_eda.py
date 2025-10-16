"""
Task 1: Exploratory Data Analysis and Feature Engineering
PowerNova Energy Optimization Capstone
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load data from actual PowerNova dataset
df = pd.read_csv('data/smart_energy_data_v2.csv')

def explore_energy_data(df):
    """Conduct thorough exploratory analysis"""
    analysis_results = {}
    
    # Basic data overview
    print("=" * 80)
    print("TASK 1: EXPLORATORY DATA ANALYSIS")
    print("=" * 80)
    print("\n1. BASIC INFO:")
    print(df.info())
    
    print("\n2. MISSING VALUES:")
    missing_vals = df.isnull().sum()
    print(missing_vals)
    analysis_results['missing_values'] = missing_vals
    
    print("\n3. SUMMARY STATISTICS:")
    print(df.describe())
    
    # Data quality
    duplicates = df.duplicated().sum()
    analysis_results['duplicates'] = duplicates
    print(f"\n4. DUPLICATED ROWS: {duplicates}")
    
    # Distribution of numerical features
    print("\n5. CREATING DISTRIBUTION PLOTS...")
    numeric_cols = df.select_dtypes(include=np.number).columns
    fig, axes = plt.subplots(4, 3, figsize=(15, 12))
    axes = axes.flatten()
    
    for idx, col in enumerate(numeric_cols):
        if idx < len(axes):
            sns.histplot(df[col], kde=True, bins=30, ax=axes[idx])
            axes[idx].set_title(f'Distribution of {col}')
            axes[idx].grid(True, alpha=0.3)
    
    for idx in range(len(numeric_cols), len(axes)):
        axes[idx].axis('off')
    
    plt.tight_layout()
    plt.savefig('distributions.png', dpi=100, bbox_inches='tight')
    print("   Saved: distributions.png")
    
    # Correlation analysis
    print("\n6. CREATING CORRELATION HEATMAP...")
    plt.figure(figsize=(14, 10))
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f", 
                square=True, center=0)
    plt.title('Correlation Matrix')
    plt.tight_layout()
    plt.savefig('correlation_matrix.png', dpi=100, bbox_inches='tight')
    print("   Saved: correlation_matrix.png")
    analysis_results['correlation_matrix'] = corr
    
    return analysis_results

def engineer_features(df):
    """Create advanced features for energy analysis"""
    df = df.copy()
    
    print("\n" + "=" * 80)
    print("FEATURE ENGINEERING")
    print("=" * 80)
    
    # Map month names to numbers and seasons
    month_map = {'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'May': 5, 'Jun': 6,
                 'Jul': 7, 'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12}
    season_map = {
        'winter': ['Dec', 'Jan', 'Feb'],
        'spring': ['Mar', 'Apr', 'May'],
        'summer': ['Jun', 'Jul', 'Aug'],
        'fall': ['Sep', 'Oct', 'Nov']
    }
    
    df['month_num'] = df['month'].map(month_map)
    
    def get_season(month):
        for season, months in season_map.items():
            if month in months:
                return season
        return 'unknown'
    
    df['season'] = df['month'].apply(get_season)
    
    # Temporal patterns
    df['is_weekend'] = df['day_of_week'].isin(['Sat', 'Sun']).astype(int)
    df['work_from_home_ratio'] = df['work_from_home_days'] / 7
    
    # Environmental interactions - discomfort index
    df['discomfort_index'] = 0.5 * (df['temperature_out'] + 61.0 +
                                    ((df['temperature_out'] - 68.0) * 1.2) +
                                    (df['humidity_out'] * 0.094))
    
    # Temperature deviation from comfortable range (18-24°C)
    df['temp_extreme'] = ((df['temperature_out'] < 18) | (df['temperature_out'] > 24)).astype(int)
    
    # Solar panel impact
    df['solar_adjusted_usage'] = np.where(df['has_solar'] == 1, 
                                           df['energy_consumption'] * 1.25,  # Estimate pre-solar usage
                                           df['energy_consumption'])
    
    # Household efficiency metrics
    df['usage_per_m2'] = df['energy_consumption'] / (df['home_size'] + 1)
    df['usage_per_device'] = df['energy_consumption'] / (df['device_count'] + 1)
    df['usage_per_child'] = df['energy_consumption'] / (df['num_children'] + 1)
    
    # Device density
    df['device_density'] = df['device_count'] / (df['home_size'] + 1)
    
    # Normalize usage by baseline
    df['usage_vs_baseline'] = df['energy_consumption'] / (df['avg_daily_usage'] + 1e-3)
    
    # Interaction features
    df['temp_humidity_interaction'] = df['temperature_out'] * df['humidity_out'] / 100
    df['children_per_m2'] = df['num_children'] / (df['home_size'] + 1)
    
    # Encode categorical variables
    df = pd.get_dummies(df, columns=['region', 'energy_contract', 'season'], 
                        drop_first=True)
    
    print(f"\nFeatures created: {len(df.columns)} total columns")
    print(f"New engineered features: {len(df.columns) - 15}")
    print(f"Feature engineering complete!")
    
    return df

# Execute Task 1
if __name__ == "__main__":
    results = explore_energy_data(df)
    df_featurized = engineer_features(df)
    
    # Save featurized data
    df_featurized.to_csv('featurized_data.csv', index=False)
    print(f"\n\nFeaturized dataset saved: featurized_data.csv")
    print(f"Shape: {df_featurized.shape}")
    print("\nTask 1 Complete!")
