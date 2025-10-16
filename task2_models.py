"""
Task 2: Model Development - Regression and Clustering
PowerNova Energy Optimization Capstone
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.feature_selection import SelectFromModel
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import pickle

# Load featurized data
df = pd.read_csv('featurized_data.csv')

def build_consumption_model(df, target_col='energy_consumption', 
                            test_size=0.2, random_state=42):
    """Create and train energy consumption prediction model"""
    
    print("=" * 80)
    print("TASK 2A: REGRESSION MODEL - ENERGY CONSUMPTION PREDICTION")
    print("=" * 80)
    
    # Prepare target and features
    y = df[target_col]
    X = df.drop(columns=[target_col, 'user_id', 'month', 'day_of_week', 
                         'high_usage_flag'], errors='ignore')
    X = pd.get_dummies(X, drop_first=True)
    
    print(f"\n1. DATA PREPARATION:")
    print(f"   Features: {X.shape[1]}")
    print(f"   Samples: {X.shape[0]}")
    print(f"   Target: {target_col}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    print(f"\n2. TRAIN-TEST SPLIT:")
    print(f"   Training: {X_train.shape[0]} samples")
    print(f"   Testing: {X_test.shape[0]} samples")
    
    # Feature selection with RandomForest
    print(f"\n3. FEATURE SELECTION:")
    selector = SelectFromModel(
        RandomForestRegressor(n_estimators=100, random_state=random_state)
    )
    selector.fit(X_train, y_train)
    selected_features = X_train.columns[selector.get_support()]
    
    print(f"   Selected {len(selected_features)} important features:")
    for feat in selected_features:
        print(f"   - {feat}")
    
    X_train_sel = selector.transform(X_train)
    X_test_sel = selector.transform(X_test)
    
    # Train model
    print(f"\n4. MODEL TRAINING:")
    print(f"   Algorithm: Random Forest Regressor")
    print(f"   Estimators: 100")
    
    model = RandomForestRegressor(n_estimators=100, random_state=random_state)
    model.fit(X_train_sel, y_train)
    
    # Cross-validation
    print(f"\n5. CROSS-VALIDATION (3-fold):")
    cv_r2 = cross_val_score(model, X_train_sel, y_train, 
                            cv=3, scoring='r2').mean()
    print(f"   CV R²: {cv_r2:.4f}")
    
    # Test set evaluation
    print(f"\n6. TEST SET EVALUATION:")
    y_pred = model.predict(X_test_sel)
    test_r2 = r2_score(y_test, y_pred)
    test_rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    test_mae = mean_absolute_error(y_test, y_pred)
    
    print(f"   R²: {test_r2:.4f}")
    print(f"   RMSE: {test_rmse:.4f} kWh")
    print(f"   MAE: {test_mae:.4f} kWh")
    
    metrics = {
        'cv_r2': cv_r2,
        'test_r2': test_r2,
        'test_rmse': test_rmse,
        'test_mae': test_mae,
        'selected_features': list(selected_features)
    }
    
    # Save model and selector
    with open('consumption_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    with open('feature_selector.pkl', 'wb') as f:
        pickle.dump(selector, f)
    
    print(f"\n   Models saved: consumption_model.pkl, feature_selector.pkl")
    
    return model, metrics, selected_features, selector, X_test, y_test

def analyze_usage_patterns(df):
    """Perform clustering analysis on energy usage data"""
    
    print("\n" + "=" * 80)
    print("TASK 2B: CLUSTERING ANALYSIS - USAGE PATTERNS")
    print("=" * 80)
    
    # Select numerical features
    X = df.select_dtypes(include=[np.number])
    X = X.drop(columns=['user_id'], errors='ignore')
    clustering_features = X.columns
    
    print(f"\n1. DATA PREPARATION:")
    print(f"   Features used: {len(clustering_features)}")
    print(f"   Samples: {X.shape[0]}")
    
    # Scale features
    print(f"\n2. FEATURE SCALING:")
    print(f"   Method: StandardScaler")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Elbow method
    print(f"\n3. ELBOW METHOD - Finding Optimal Clusters:")
    inertias = []
    max_clusters = 10
    cluster_range = range(1, max_clusters + 1)
    
    for k in cluster_range:
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
        kmeans.fit(X_scaled)
        inertias.append(kmeans.inertia_)
        print(f"   k={k}: inertia={kmeans.inertia_:.2f}")
    
    # Plot elbow curve
    plt.figure(figsize=(10, 5))
    plt.plot(cluster_range, inertias, marker='o', linewidth=2, markersize=8)
    plt.title('Elbow Method: Inertia vs Number of Clusters', fontsize=14)
    plt.xlabel('Number of Clusters', fontsize=12)
    plt.ylabel('Inertia', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('elbow_curve.png', dpi=100, bbox_inches='tight')
    print(f"   Saved: elbow_curve.png")
    
    # Select optimal clusters
    optimal_k = 4
    print(f"\n4. OPTIMAL CLUSTERS SELECTED: {optimal_k}")
    
    # Train final clustering model
    print(f"\n5. TRAINING FINAL CLUSTERING MODEL:")
    cluster_model = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
    cluster_labels = cluster_model.fit_predict(X_scaled)
    
    # Cluster summary
    df_scaled = pd.DataFrame(X_scaled, columns=X.columns)
    df_scaled['cluster'] = cluster_labels
    cluster_summary = df_scaled.groupby('cluster').mean()
    
    print(f"\n6. CLUSTER SUMMARY (Scaled Feature Means):")
    print(cluster_summary)
    
    # Cluster sizes
    cluster_sizes = pd.Series(cluster_labels).value_counts().sort_index()
    print(f"\n7. CLUSTER SIZES:")
    for cluster_id, size in cluster_sizes.items():
        print(f"   Cluster {cluster_id}: {size} samples ({size/len(cluster_labels)*100:.1f}%)")
    
    # Save clustering model and scaler
    with open('cluster_model.pkl', 'wb') as f:
        pickle.dump(cluster_model, f)
    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    
    print(f"\n   Models saved: cluster_model.pkl, scaler.pkl")
    
    return cluster_labels, cluster_summary, cluster_model, clustering_features, scaler

# Execute Task 2
if __name__ == "__main__":
    # Regression model
    consumption_model, metrics, selected_features, selector, X_test, y_test = \
        build_consumption_model(df)
    
    # Clustering analysis
    cluster_labels, summary, cluster_model, clustering_features, scaler = \
        analyze_usage_patterns(df)
    
    # Add clusters to dataframe
    df['cluster'] = cluster_labels
    df.to_csv('data_with_clusters.csv', index=False)
    
    # Save metrics
    import json
    with open('model_metrics.json', 'w') as f:
        json.dump({k: v for k, v in metrics.items() if k != 'selected_features'}, f, indent=2)
    
    print("\n" + "=" * 80)
    print("TASK 2 COMPLETE!")
    print("=" * 80)
    print("\nFiles created:")
    print("  - consumption_model.pkl")
    print("  - feature_selector.pkl")
    print("  - cluster_model.pkl")
    print("  - scaler.pkl")
    print("  - data_with_clusters.csv")
    print("  - model_metrics.json")
    print("  - elbow_curve.png")
