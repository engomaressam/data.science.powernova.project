"""
Advanced Model Explainability using SHAP
Demonstrates model interpretability for employers/stakeholders
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pickle
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("ADVANCED FEATURE: MODEL EXPLAINABILITY WITH SHAP")
print("=" * 80)

# Load model and data
with open('consumption_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('feature_selector.pkl', 'rb') as f:
    selector = pickle.load(f)

df = pd.read_csv('featurized_data.csv')

# Prepare features
y = df['energy_consumption']
X = df.drop(columns=['energy_consumption', 'user_id', 'month', 'day_of_week', 
                     'high_usage_flag'], errors='ignore')
X = pd.get_dummies(X, drop_first=True)
X_selected = selector.transform(X)

# Get selected feature names
selected_features = X.columns[selector.get_support()].tolist()
X_selected_df = pd.DataFrame(X_selected, columns=selected_features)

print(f"\n1. MODEL INFORMATION:")
print(f"   Selected Features: {selected_features}")
print(f"   Model Type: {type(model).__name__}")
print(f"   Training Samples: {len(X_selected)}")

# Try SHAP explainability (install if available)
try:
    import shap
    
    print(f"\n2. SHAP ANALYSIS:")
    print("   Computing SHAP values...")
    
    # Use TreeExplainer for Random Forest
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X_selected_df[:100])  # Sample for speed
    
    # Summary plot
    plt.figure(figsize=(10, 6))
    shap.summary_plot(shap_values, X_selected_df[:100], 
                     plot_type="bar", show=False)
    plt.title('Feature Importance (SHAP Values)', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('shap_feature_importance.png', dpi=150, bbox_inches='tight')
    print("   ✓ Saved: shap_feature_importance.png")
    plt.close()
    
    # Detailed summary plot
    plt.figure(figsize=(10, 6))
    shap.summary_plot(shap_values, X_selected_df[:100], show=False)
    plt.title('SHAP Summary Plot - Feature Impact', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('shap_summary_detailed.png', dpi=150, bbox_inches='tight')
    print("   ✓ Saved: shap_summary_detailed.png")
    plt.close()
    
    # Single prediction explanation
    sample_idx = 0
    plt.figure(figsize=(10, 6))
    shap.waterfall_plot(shap.Explanation(values=shap_values[sample_idx],
                                        base_values=explainer.expected_value,
                                        data=X_selected_df.iloc[sample_idx],
                                        feature_names=selected_features),
                       show=False)
    plt.title('Single Prediction Explanation (Sample)', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('shap_waterfall_example.png', dpi=150, bbox_inches='tight')
    print("   ✓ Saved: shap_waterfall_example.png")
    plt.close()
    
    print("\n   SHAP analysis complete!")
    
except ImportError:
    print("\n   ⚠️  SHAP not installed. Using alternative explainability methods.")
    
    # Fallback: Feature importance from Random Forest
    print("\n2. FEATURE IMPORTANCE ANALYSIS:")
    importance = model.feature_importances_
    feature_importance = pd.DataFrame({
        'feature': selected_features,
        'importance': importance
    }).sort_values('importance', ascending=False)
    
    print("\n   Feature Importance Ranking:")
    for idx, row in feature_importance.iterrows():
        print(f"   {row['feature']}: {row['importance']:.4f}")
    
    # Visualization
    plt.figure(figsize=(10, 6))
    plt.barh(feature_importance['feature'], feature_importance['importance'])
    plt.xlabel('Importance Score', fontsize=12)
    plt.title('Feature Importance from Random Forest', fontsize=14, fontweight='bold')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('feature_importance_analysis.png', dpi=150, bbox_inches='tight')
    print("\n   ✓ Saved: feature_importance_analysis.png")
    plt.close()

print("\n" + "=" * 80)
print("EXPLAINABILITY ANALYSIS COMPLETE!")
print("=" * 80)
print("\nGenerated Files:")
print("  - shap_feature_importance.png (if SHAP available)")
print("  - shap_summary_detailed.png (if SHAP available)")
print("  - shap_waterfall_example.png (if SHAP available)")
print("  - feature_importance_analysis.png (fallback)")
