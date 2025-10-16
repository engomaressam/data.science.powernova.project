"""
Advanced Model Comparison
Demonstrates evaluation of multiple ML algorithms
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import time
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("ADVANCED FEATURE: COMPREHENSIVE MODEL COMPARISON")
print("=" * 80)

# Load data
df = pd.read_csv('featurized_data.csv')

# Prepare features
y = df['energy_consumption']
X = df.drop(columns=['energy_consumption', 'user_id', 'month', 'day_of_week', 
                     'high_usage_flag'], errors='ignore')
X = pd.get_dummies(X, drop_first=True)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\n1. DATA PREPARATION:")
print(f"   Training samples: {len(X_train)}")
print(f"   Testing samples: {len(X_test)}")
print(f"   Features: {X.shape[1]}")

# Define models to compare
models = {
    'Linear Regression': LinearRegression(),
    'Ridge Regression': Ridge(alpha=1.0),
    'Lasso Regression': Lasso(alpha=0.1),
    'Decision Tree': DecisionTreeRegressor(max_depth=10, random_state=42),
    'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
    'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42)
}

# Try to add advanced models if available
try:
    import xgboost as xgb
    models['XGBoost'] = xgb.XGBRegressor(n_estimators=100, random_state=42, verbosity=0)
    print("   ✓ XGBoost available")
except ImportError:
    print("   ⚠️  XGBoost not available")

try:
    import lightgbm as lgb
    models['LightGBM'] = lgb.LGBMRegressor(n_estimators=100, random_state=42, verbose=-1)
    print("   ✓ LightGBM available")
except ImportError:
    print("   ⚠️  LightGBM not available")

print(f"\n2. TRAINING AND EVALUATING {len(models)} MODELS:")
print("=" * 80)

results = []

for name, model in models.items():
    print(f"\n   {name}:")
    
    # Training time
    start_time = time.time()
    model.fit(X_train, y_train)
    train_time = time.time() - start_time
    
    # Predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Metrics
    train_r2 = r2_score(y_train, y_pred_train)
    test_r2 = r2_score(y_test, y_pred_test)
    test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
    test_mae = mean_absolute_error(y_test, y_pred_test)
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=3, scoring='r2')
    cv_r2 = cv_scores.mean()
    
    results.append({
        'Model': name,
        'Train R²': train_r2,
        'Test R²': test_r2,
        'CV R² (3-fold)': cv_r2,
        'Test RMSE': test_rmse,
        'Test MAE': test_mae,
        'Training Time (s)': train_time
    })
    
    print(f"      Train R²: {train_r2:.4f}")
    print(f"      Test R²: {test_r2:.4f}")
    print(f"      CV R²: {cv_r2:.4f}")
    print(f"      RMSE: {test_rmse:.4f} kWh")
    print(f"      MAE: {test_mae:.4f} kWh")
    print(f"      Training Time: {train_time:.3f}s")

# Create results dataframe
results_df = pd.DataFrame(results).sort_values('Test R²', ascending=False)

print("\n" + "=" * 80)
print("3. COMPARISON SUMMARY:")
print("=" * 80)
print(results_df.to_string(index=False))

# Save results
results_df.to_csv('model_comparison_results.csv', index=False)
print("\n   ✓ Saved: model_comparison_results.csv")

# Visualizations
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# R² Comparison
ax1 = axes[0, 0]
x_pos = np.arange(len(results_df))
ax1.barh(x_pos, results_df['Test R²'], alpha=0.7, color='steelblue')
ax1.set_yticks(x_pos)
ax1.set_yticklabels(results_df['Model'])
ax1.set_xlabel('R² Score', fontsize=11)
ax1.set_title('Model Performance Comparison (R²)', fontsize=13, fontweight='bold')
ax1.invert_yaxis()
ax1.grid(True, alpha=0.3, axis='x')

# RMSE Comparison
ax2 = axes[0, 1]
ax2.barh(x_pos, results_df['Test RMSE'], alpha=0.7, color='coral')
ax2.set_yticks(x_pos)
ax2.set_yticklabels(results_df['Model'])
ax2.set_xlabel('RMSE (kWh)', fontsize=11)
ax2.set_title('Prediction Error Comparison (RMSE)', fontsize=13, fontweight='bold')
ax2.invert_yaxis()
ax2.grid(True, alpha=0.3, axis='x')

# Training Time vs Performance
ax3 = axes[1, 0]
scatter = ax3.scatter(results_df['Training Time (s)'], results_df['Test R²'],
                     s=200, alpha=0.6, c=results_df['Test R²'], cmap='viridis')
for idx, row in results_df.iterrows():
    ax3.annotate(row['Model'], (row['Training Time (s)'], row['Test R²']),
                fontsize=9, ha='right')
ax3.set_xlabel('Training Time (seconds)', fontsize=11)
ax3.set_ylabel('Test R²', fontsize=11)
ax3.set_title('Efficiency vs Performance Trade-off', fontsize=13, fontweight='bold')
ax3.grid(True, alpha=0.3)
plt.colorbar(scatter, ax=ax3, label='R² Score')

# CV vs Test R² (Overfitting detection)
ax4 = axes[1, 1]
ax4.scatter(results_df['CV R² (3-fold)'], results_df['Test R²'], 
           s=200, alpha=0.6, color='green')
for idx, row in results_df.iterrows():
    ax4.annotate(row['Model'], (row['CV R² (3-fold)'], row['Test R²']),
                fontsize=9, ha='right')
# Diagonal line (perfect agreement)
lims = [0.9, 1.0]
ax4.plot(lims, lims, 'r--', alpha=0.5, label='Perfect Agreement')
ax4.set_xlabel('Cross-Validation R²', fontsize=11)
ax4.set_ylabel('Test R²', fontsize=11)
ax4.set_title('Overfitting Analysis (CV vs Test)', fontsize=13, fontweight='bold')
ax4.legend()
ax4.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('model_comparison_analysis.png', dpi=150, bbox_inches='tight')
print("   ✓ Saved: model_comparison_analysis.png")
plt.close()

# Best model summary
best_model = results_df.iloc[0]
print("\n" + "=" * 80)
print("4. BEST MODEL RECOMMENDATION:")
print("=" * 80)
print(f"\n   Model: {best_model['Model']}")
print(f"   Test R²: {best_model['Test R²']:.4f}")
print(f"   RMSE: {best_model['Test RMSE']:.4f} kWh")
print(f"   MAE: {best_model['Test MAE']:.4f} kWh")
print(f"   Training Time: {best_model['Training Time (s)']:.3f}s")
print(f"\n   Recommendation: {best_model['Model']} offers the best balance")
print(f"   of accuracy ({best_model['Test R²']:.4f} R²) and interpretability.")

print("\n" + "=" * 80)
print("MODEL COMPARISON COMPLETE!")
print("=" * 80)
