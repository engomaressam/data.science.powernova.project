"""
Task 3: Model Deployment - AWS S3 Integration (Simulated)
PowerNova Energy Optimization Capstone

Note: This simulates AWS S3 deployment without requiring actual AWS credentials.
In production, you would use boto3 with real AWS credentials.
"""
import pandas as pd
import numpy as np
import pickle
import os
import json
from pathlib import Path

# Simulate S3 bucket as local directory
S3_BUCKET_PATH = Path('s3_simulation_bucket')

def setup_s3_simulation():
    """Create local directory structure to simulate S3 bucket"""
    S3_BUCKET_PATH.mkdir(exist_ok=True)
    models_path = S3_BUCKET_PATH / 'energy_models'
    models_path.mkdir(exist_ok=True)
    return models_path

def deploy_energy_models(models, config):
    """
    Deploy models for production use by saving to S3 (simulated) and loading for inference
    Returns: Loaded models ready for prediction
    """
    print("=" * 80)
    print("TASK 3: MODEL DEPLOYMENT (AWS S3 SIMULATION)")
    print("=" * 80)
    
    print(f"\n1. DEPLOYMENT CONFIGURATION:")
    print(f"   Bucket: {config['bucket']} (simulated)")
    print(f"   Model Prefix: {config['model_prefix']}")
    print(f"   Models to deploy: {len(models)}")
    
    # Setup S3 simulation
    models_path = setup_s3_simulation()
    
    loaded_models = {}
    
    print(f"\n2. UPLOADING MODELS TO S3:")
    for name, model in models.items():
        try:
            # Save model to S3 (simulated as local file)
            s3_key = f"{config['model_prefix']}/{name}.pkl"
            model_path = S3_BUCKET_PATH / f"{s3_key}"
            
            with open(model_path, 'wb') as f:
                pickle.dump(model, f)
            
            print(f"   ✓ Uploaded: {name}.pkl to s3://{config['bucket']}/{s3_key}")
            
        except Exception as e:
            print(f"   ✗ Failed to upload '{name}': {e}")
            continue
    
    print(f"\n3. LOADING MODELS FROM S3:")
    for name in models.keys():
        try:
            # Load model from S3 (simulated)
            s3_key = f"{config['model_prefix']}/{name}.pkl"
            model_path = S3_BUCKET_PATH / f"{s3_key}"
            
            with open(model_path, 'rb') as f:
                loaded_model = pickle.load(f)
            
            loaded_models[name] = loaded_model
            print(f"   ✓ Loaded: {name} from s3://{config['bucket']}/{s3_key}")
            
        except Exception as e:
            print(f"   ✗ Failed to load '{name}': {e}")
    
    return loaded_models

def batch_inference(deployed_models, test_data, clustering_features, selector):
    """Perform batch inference on test data"""
    print("\n4. BATCH INFERENCE:")
    print(f"   Test samples: {len(test_data)}")
    
    # Prepare features for consumption model
    X_test = test_data.drop(columns=['energy_consumption', 'user_id', 
                                     'month', 'day_of_week', 'cluster', 
                                     'high_usage_flag'], 
                            errors='ignore')
    X_test = pd.get_dummies(X_test, drop_first=True)
    X_test_sel = selector.transform(X_test)
    
    # Prepare features for clustering
    X_cluster = test_data[clustering_features]
    
    # Load scaler
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    X_scaled_test = scaler.transform(X_cluster)
    
    # Make predictions
    consumption_preds = deployed_models['consumption_model'].predict(X_test_sel)
    cluster_labels = deployed_models['cluster_model'].predict(X_scaled_test)
    
    print(f"   ✓ Energy consumption predictions: {len(consumption_preds)}")
    print(f"   ✓ Cluster assignments: {len(cluster_labels)}")
    
    # Create predictions dataframe
    predictions_df = test_data.copy()
    predictions_df['predicted_energy_consumption'] = consumption_preds
    predictions_df['assigned_cluster'] = cluster_labels
    predictions_df['prediction_error'] = np.abs(
        predictions_df['energy_consumption'] - consumption_preds
    )
    
    return predictions_df

def save_deployment_artifacts(predictions_df, config):
    """Save deployment artifacts and metadata"""
    print("\n5. SAVING DEPLOYMENT ARTIFACTS:")
    
    # Save predictions
    predictions_file = 'production_predictions.csv'
    predictions_df.to_csv(predictions_file, index=False)
    print(f"   ✓ Predictions saved: {predictions_file}")
    
    # Create deployment metadata
    metadata = {
        'deployment_timestamp': pd.Timestamp.now().isoformat(),
        'bucket': config['bucket'],
        'model_prefix': config['model_prefix'],
        'total_predictions': len(predictions_df),
        'average_prediction': float(predictions_df['predicted_energy_consumption'].mean()),
        'average_error': float(predictions_df['prediction_error'].mean()),
        'cluster_distribution': predictions_df['assigned_cluster'].value_counts().to_dict()
    }
    
    metadata_file = 'deployment_metadata.json'
    with open(metadata_file, 'w') as f:
        json.dump(metadata, f, indent=2)
    print(f"   ✓ Metadata saved: {metadata_file}")
    
    # Save deployment summary
    summary = f"""
DEPLOYMENT SUMMARY
==================
Timestamp: {metadata['deployment_timestamp']}
S3 Bucket: {metadata['bucket']}
Model Prefix: {metadata['model_prefix']}
Total Predictions: {metadata['total_predictions']}
Average Predicted Consumption: {metadata['average_prediction']:.2f} kWh
Average Prediction Error: {metadata['average_error']:.2f} kWh

Cluster Distribution:
"""
    for cluster, count in sorted(metadata['cluster_distribution'].items()):
        pct = count / metadata['total_predictions'] * 100
        summary += f"  Cluster {cluster}: {count} samples ({pct:.1f}%)\n"
    
    summary_file = 'deployment_summary.txt'
    with open(summary_file, 'w') as f:
        f.write(summary)
    print(f"   ✓ Summary saved: {summary_file}")
    
    return metadata

# Execute Task 3
if __name__ == "__main__":
    # Load models
    print("Loading trained models...")
    with open('consumption_model.pkl', 'rb') as f:
        consumption_model = pickle.load(f)
    with open('cluster_model.pkl', 'rb') as f:
        cluster_model = pickle.load(f)
    with open('feature_selector.pkl', 'rb') as f:
        selector = pickle.load(f)
    
    # Load data
    df = pd.read_csv('data_with_clusters.csv')
    
    # Get clustering features (same as training - all numerical features except cluster)
    X_cluster_all = df.select_dtypes(include=['number'])
    X_cluster_all = X_cluster_all.drop(columns=['user_id', 'cluster'], errors='ignore')
    clustering_features = X_cluster_all.columns.tolist()
    
    # Prepare models dictionary
    models = {
        'consumption_model': consumption_model,
        'cluster_model': cluster_model
    }
    
    # Deployment configuration
    config = {
        'bucket': 'power-nova-bucket',
        'model_prefix': 'energy_models'
    }
    
    # Deploy models
    deployed_models = deploy_energy_models(models, config)
    
    # Create test dataset (20% of data)
    from sklearn.model_selection import train_test_split
    _, test_df = train_test_split(df, test_size=0.2, random_state=42)
    
    # Perform batch inference
    predictions_df = batch_inference(deployed_models, test_df, 
                                     clustering_features, selector)
    
    # Save deployment artifacts
    metadata = save_deployment_artifacts(predictions_df, config)
    
    print("\n" + "=" * 80)
    print("TASK 3 COMPLETE!")
    print("=" * 80)
    print("\nDeployment Files Created:")
    print("  - s3_simulation_bucket/energy_models/consumption_model.pkl")
    print("  - s3_simulation_bucket/energy_models/cluster_model.pkl")
    print("  - production_predictions.csv")
    print("  - deployment_metadata.json")
    print("  - deployment_summary.txt")
    
    print(f"\nDeployment Statistics:")
    print(f"  Total Predictions: {metadata['total_predictions']}")
    print(f"  Avg Predicted Consumption: {metadata['average_prediction']:.2f} kWh")
    print(f"  Avg Prediction Error: {metadata['average_error']:.2f} kWh")
