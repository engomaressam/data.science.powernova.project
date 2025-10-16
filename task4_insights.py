"""
Task 4: Results Analysis and Recommendations
PowerNova Energy Optimization Capstone
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import json

def load_data_and_metrics():
    """Load predictions and model metrics"""
    predictions_df = pd.read_csv('production_predictions.csv')
    
    with open('model_metrics.json', 'r') as f:
        metrics = json.load(f)
    
    with open('deployment_metadata.json', 'r') as f:
        deployment = json.load(f)
    
    # Load cluster summary from data
    cluster_summary = predictions_df.groupby('assigned_cluster').agg({
        'energy_consumption': ['mean', 'std'],
        'predicted_energy_consumption': 'mean',
        'home_size': 'mean',
        'num_children': 'mean',
        'device_count': 'mean',
        'has_solar': 'mean',
        'temperature_out': 'mean',
        'high_usage_flag': 'mean'
    }).round(2)
    
    return predictions_df, metrics, deployment, cluster_summary

def generate_insights(predictions_df, metrics, deployment, cluster_summary):
    """Create business insights from model results"""
    
    print("=" * 80)
    print("TASK 4: RESULTS ANALYSIS AND RECOMMENDATIONS")
    print("=" * 80)
    
    insights = {}
    
    # 1. Performance Summary
    print("\n1. MODEL PERFORMANCE SUMMARY:")
    print(f"   Cross-Validation R²: {metrics['cv_r2']:.4f}")
    print(f"   Test Set R²: {metrics['test_r2']:.4f}")
    print(f"   Test RMSE: {metrics['test_rmse']:.4f} kWh")
    print(f"   Test MAE: {metrics['test_mae']:.4f} kWh")
    print(f"\n   → Model explains {metrics['test_r2']*100:.2f}% of energy consumption variance")
    print(f"   → Average prediction error: {metrics['test_mae']:.2f} kWh")
    
    insights['performance'] = {
        'cv_r2': metrics['cv_r2'],
        'test_r2': metrics['test_r2'],
        'rmse': metrics['test_rmse'],
        'mae': metrics['test_mae']
    }
    
    # 2. Cluster Analysis
    print("\n2. CUSTOMER SEGMENTATION (CLUSTERING ANALYSIS):")
    print(f"\n   Identified {len(cluster_summary)} distinct usage patterns:")
    
    cluster_sizes = predictions_df['assigned_cluster'].value_counts().sort_index()
    cluster_mean_consumption = predictions_df.groupby('assigned_cluster')['energy_consumption'].mean()
    overall_mean = predictions_df['energy_consumption'].mean()
    
    for cluster_id in sorted(cluster_summary.index):
        size = cluster_sizes[cluster_id]
        pct = size / len(predictions_df) * 100
        mean_cons = cluster_mean_consumption[cluster_id]
        diff_from_avg = ((mean_cons - overall_mean) / overall_mean) * 100
        
        print(f"\n   Cluster {cluster_id}: {size} customers ({pct:.1f}%)")
        print(f"   - Avg consumption: {mean_cons:.2f} kWh ({diff_from_avg:+.1f}% vs overall)")
        print(f"   - Avg home size: {cluster_summary.loc[cluster_id, ('home_size', 'mean')]:.1f} m²")
        print(f"   - Avg children: {cluster_summary.loc[cluster_id, ('num_children', 'mean')]:.1f}")
        print(f"   - Avg devices: {cluster_summary.loc[cluster_id, ('device_count', 'mean')]:.1f}")
        print(f"   - Solar adoption: {cluster_summary.loc[cluster_id, ('has_solar', 'mean')]*100:.1f}%")
        print(f"   - High usage rate: {cluster_summary.loc[cluster_id, ('high_usage_flag', 'mean')]*100:.1f}%")
    
    insights['cluster_sizes'] = cluster_sizes.to_dict()
    insights['cluster_mean_consumption'] = cluster_mean_consumption.to_dict()
    
    # 3. Key Findings
    print("\n3. KEY FINDINGS:")
    
    # High vs low consumption clusters
    high_consumption_clusters = cluster_mean_consumption[
        cluster_mean_consumption > overall_mean
    ].index.tolist()
    low_consumption_clusters = cluster_mean_consumption[
        cluster_mean_consumption <= overall_mean
    ].index.tolist()
    
    print(f"   → High consumption clusters: {high_consumption_clusters}")
    print(f"   → Low consumption clusters: {low_consumption_clusters}")
    
    # Solar impact analysis
    solar_users = predictions_df[predictions_df['has_solar'] == 1]
    non_solar_users = predictions_df[predictions_df['has_solar'] == 0]
    solar_savings = non_solar_users['energy_consumption'].mean() - solar_users['energy_consumption'].mean()
    solar_savings_pct = (solar_savings / non_solar_users['energy_consumption'].mean()) * 100
    
    print(f"\n   Solar Panel Impact:")
    print(f"   - Average consumption without solar: {non_solar_users['energy_consumption'].mean():.2f} kWh")
    print(f"   - Average consumption with solar: {solar_users['energy_consumption'].mean():.2f} kWh")
    print(f"   - Average savings: {solar_savings:.2f} kWh ({solar_savings_pct:.1f}%)")
    
    insights['solar_impact'] = {
        'with_solar': float(solar_users['energy_consumption'].mean()),
        'without_solar': float(non_solar_users['energy_consumption'].mean()),
        'savings_kwh': float(solar_savings),
        'savings_pct': float(solar_savings_pct)
    }
    
    # 4. Actionable Recommendations
    print("\n4. ACTIONABLE RECOMMENDATIONS:")
    
    recommendations = []
    
    # Cluster-specific recommendations
    for cluster_id in high_consumption_clusters:
        size = cluster_sizes[cluster_id]
        mean_cons = cluster_mean_consumption[cluster_id]
        rec = (f"Cluster {cluster_id} ({size} customers): High consumption pattern "
               f"({mean_cons:.1f} kWh avg). Recommend energy audit programs, "
               f"smart thermostat installation, and time-of-use rate plans.")
        recommendations.append(rec)
        print(f"\n   → {rec}")
    
    # Solar adoption recommendation
    solar_potential = len(predictions_df[
        (predictions_df['has_solar'] == 0) & 
        (predictions_df['energy_consumption'] > overall_mean)
    ])
    rec = (f"Solar Adoption: {solar_potential} high-consumption customers without solar. "
           f"Promote solar installation programs with estimated {solar_savings_pct:.1f}% savings.")
    recommendations.append(rec)
    print(f"\n   → {rec}")
    
    # General optimization
    rec = ("Demand Response: Implement peak-load management programs for high-consumption "
           "periods. Target customers in high-usage clusters for participation incentives.")
    recommendations.append(rec)
    print(f"\n   → {rec}")
    
    insights['recommendations'] = recommendations
    
    return insights

def create_visualizations(predictions_df):
    """Create comprehensive visualizations"""
    
    print("\n5. GENERATING VISUALIZATIONS:")
    
    # Set style
    sns.set_style("whitegrid")
    
    # Figure 1: Cluster Analysis
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # Cluster sizes
    cluster_sizes = predictions_df['assigned_cluster'].value_counts().sort_index()
    axes[0, 0].bar(cluster_sizes.index, cluster_sizes.values, color='steelblue', alpha=0.7)
    axes[0, 0].set_title('Customer Distribution by Cluster', fontsize=14, fontweight='bold')
    axes[0, 0].set_xlabel('Cluster', fontsize=12)
    axes[0, 0].set_ylabel('Number of Customers', fontsize=12)
    axes[0, 0].grid(True, alpha=0.3)
    
    # Average consumption by cluster
    cluster_mean = predictions_df.groupby('assigned_cluster')['energy_consumption'].mean()
    axes[0, 1].bar(cluster_mean.index, cluster_mean.values, color='coral', alpha=0.7)
    axes[0, 1].axhline(y=predictions_df['energy_consumption'].mean(), 
                       color='red', linestyle='--', label='Overall Average')
    axes[0, 1].set_title('Average Energy Consumption by Cluster', fontsize=14, fontweight='bold')
    axes[0, 1].set_xlabel('Cluster', fontsize=12)
    axes[0, 1].set_ylabel('Energy Consumption (kWh)', fontsize=12)
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Consumption distribution by cluster
    predictions_df.boxplot(column='energy_consumption', by='assigned_cluster', ax=axes[1, 0])
    axes[1, 0].set_title('Energy Consumption Distribution by Cluster', 
                         fontsize=14, fontweight='bold')
    axes[1, 0].set_xlabel('Cluster', fontsize=12)
    axes[1, 0].set_ylabel('Energy Consumption (kWh)', fontsize=12)
    plt.sca(axes[1, 0])
    plt.xticks(rotation=0)
    
    # Solar vs Non-Solar
    solar_comparison = predictions_df.groupby('has_solar')['energy_consumption'].mean()
    labels = ['Without Solar', 'With Solar']
    axes[1, 1].bar(labels, solar_comparison.values, color=['lightcoral', 'lightgreen'], alpha=0.7)
    axes[1, 1].set_title('Solar Panel Impact on Consumption', fontsize=14, fontweight='bold')
    axes[1, 1].set_ylabel('Average Energy Consumption (kWh)', fontsize=12)
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('cluster_analysis.png', dpi=100, bbox_inches='tight')
    print("   ✓ Saved: cluster_analysis.png")
    
    # Figure 2: Prediction Performance
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    # Actual vs Predicted scatter
    axes[0].scatter(predictions_df['energy_consumption'], 
                   predictions_df['predicted_energy_consumption'],
                   alpha=0.3, s=10)
    min_val = min(predictions_df['energy_consumption'].min(), 
                  predictions_df['predicted_energy_consumption'].min())
    max_val = max(predictions_df['energy_consumption'].max(), 
                  predictions_df['predicted_energy_consumption'].max())
    axes[0].plot([min_val, max_val], [min_val, max_val], 'r--', linewidth=2)
    axes[0].set_title('Actual vs Predicted Energy Consumption', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Actual Consumption (kWh)', fontsize=12)
    axes[0].set_ylabel('Predicted Consumption (kWh)', fontsize=12)
    axes[0].grid(True, alpha=0.3)
    
    # Prediction error distribution
    axes[1].hist(predictions_df['prediction_error'], bins=50, color='purple', alpha=0.7)
    axes[1].set_title('Prediction Error Distribution', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Absolute Error (kWh)', fontsize=12)
    axes[1].set_ylabel('Frequency', fontsize=12)
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('prediction_performance.png', dpi=100, bbox_inches='tight')
    print("   ✓ Saved: prediction_performance.png")
    
    plt.close('all')

def save_insights_report(insights):
    """Save comprehensive insights report"""
    
    print("\n6. SAVING INSIGHTS REPORT:")
    
    report = f"""
================================================================================
POWERNOVA ENERGY OPTIMIZATION - INSIGHTS REPORT
================================================================================

EXECUTIVE SUMMARY
-----------------
This report presents key findings from the PowerNova residential energy 
optimization machine learning project. The analysis reveals actionable insights
for reducing energy consumption and improving customer engagement.

MODEL PERFORMANCE
-----------------
• Cross-Validation R²: {insights['performance']['cv_r2']:.4f}
• Test Set R²: {insights['performance']['test_r2']:.4f}
• RMSE: {insights['performance']['rmse']:.4f} kWh
• MAE: {insights['performance']['mae']:.4f} kWh

The model demonstrates excellent predictive accuracy, explaining 
{insights['performance']['test_r2']*100:.2f}% of variance in energy consumption.

CUSTOMER SEGMENTATION
---------------------
Analysis identified {len(insights['cluster_sizes'])} distinct customer segments:

"""
    
    for cluster_id, size in sorted(insights['cluster_sizes'].items()):
        mean_cons = insights['cluster_mean_consumption'][cluster_id]
        pct = size / sum(insights['cluster_sizes'].values()) * 100
        report += f"Cluster {cluster_id}: {size} customers ({pct:.1f}%) - {mean_cons:.2f} kWh avg\n"
    
    report += f"""
SOLAR PANEL IMPACT
------------------
• Consumption without solar: {insights['solar_impact']['without_solar']:.2f} kWh
• Consumption with solar: {insights['solar_impact']['with_solar']:.2f} kWh
• Average savings: {insights['solar_impact']['savings_kwh']:.2f} kWh ({insights['solar_impact']['savings_pct']:.1f}%)

Solar panels demonstrate significant impact on energy consumption reduction.

RECOMMENDATIONS
---------------
"""
    
    for i, rec in enumerate(insights['recommendations'], 1):
        report += f"\n{i}. {rec}\n"
    
    report += """

NEXT STEPS
----------
1. Implement targeted energy efficiency programs for high-consumption clusters
2. Launch solar adoption campaign for customers without solar panels
3. Develop predictive alerts for abnormal consumption patterns
4. Create personalized energy-saving recommendations dashboard
5. Monitor model performance and retrain quarterly with new data

================================================================================
Report Generated: """ + pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S') + """
================================================================================
"""
    
    with open('insights_report.txt', 'w') as f:
        f.write(report)
    print("   ✓ Saved: insights_report.txt")
    
    # Save insights as JSON
    with open('insights.json', 'w') as f:
        json.dump(insights, f, indent=2)
    print("   ✓ Saved: insights.json")

# Execute Task 4
if __name__ == "__main__":
    # Load data and metrics
    predictions_df, metrics, deployment, cluster_summary = load_data_and_metrics()
    
    # Generate insights
    insights = generate_insights(predictions_df, metrics, deployment, cluster_summary)
    
    # Create visualizations
    create_visualizations(predictions_df)
    
    # Save report
    save_insights_report(insights)
    
    print("\n" + "=" * 80)
    print("TASK 4 COMPLETE!")
    print("=" * 80)
    print("\nFiles Created:")
    print("  - cluster_analysis.png")
    print("  - prediction_performance.png")
    print("  - insights_report.txt")
    print("  - insights.json")
