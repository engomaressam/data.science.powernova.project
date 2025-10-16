"""
Advanced ROI Calculator & Business Impact Simulator
Demonstrates business value quantification for stakeholders
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import json

print("=" * 80)
print("ADVANCED FEATURE: ROI CALCULATOR & BUSINESS IMPACT SIMULATOR")
print("=" * 80)

# Load predictions and cluster data
predictions_df = pd.read_csv('production_predictions.csv')

# Business parameters
ELECTRICITY_RATE = 0.15  # $/kWh
SOLAR_INSTALLATION_COST = 15000  # $ per installation
SMART_THERMOSTAT_COST = 250  # $ per unit
ENERGY_AUDIT_COST = 150  # $ per audit
MONTHLY_PROGRAM_OVERHEAD = 5000  # $ operations cost

print("\n1. BUSINESS PARAMETERS:")
print(f"   Electricity Rate: ${ELECTRICITY_RATE}/kWh")
print(f"   Solar Installation Cost: ${SOLAR_INSTALLATION_COST:,}")
print(f"   Smart Thermostat Cost: ${SMART_THERMOSTAT_COST:,}")
print(f"   Energy Audit Cost: ${ENERGY_AUDIT_COST:,}")
print(f"   Monthly Program Overhead: ${MONTHLY_PROGRAM_OVERHEAD:,}")

# Cluster analysis
cluster_stats = predictions_df.groupby('assigned_cluster').agg({
    'energy_consumption': ['mean', 'count'],
    'has_solar': 'mean',
    'high_usage_flag': 'mean'
}).round(2)

print("\n2. CUSTOMER SEGMENT ANALYSIS:")
print("=" * 80)
for cluster_id in sorted(predictions_df['assigned_cluster'].unique()):
    cluster_data = predictions_df[predictions_df['assigned_cluster'] == cluster_id]
    count = len(cluster_data)
    avg_consumption = cluster_data['energy_consumption'].mean()
    solar_rate = cluster_data['has_solar'].mean()
    high_usage_rate = cluster_data['high_usage_flag'].mean()
    
    print(f"\n   Cluster {cluster_id}:")
    print(f"   - Customers: {count}")
    print(f"   - Avg Consumption: {avg_consumption:.2f} kWh/day")
    print(f"   - Solar Adoption: {solar_rate*100:.1f}%")
    print(f"   - High Usage Rate: {high_usage_rate*100:.1f}%")

# Identify target segments
high_consumption_no_solar = predictions_df[
    (predictions_df['has_solar'] == 0) & 
    (predictions_df['energy_consumption'] > predictions_df['energy_consumption'].median())
]

high_usage_cluster = predictions_df[predictions_df['high_usage_flag'] == 1]

print("\n3. INTERVENTION OPPORTUNITIES:")
print("=" * 80)
print(f"   High consumption without solar: {len(high_consumption_no_solar)} customers")
print(f"   High usage customers: {len(high_usage_cluster)} customers")

# ROI Calculations
print("\n4. ROI ANALYSIS - SOLAR ADOPTION PROGRAM:")
print("=" * 80)

# Solar program for high consumption customers
solar_targets = len(high_consumption_no_solar)
solar_avg_consumption = high_consumption_no_solar['energy_consumption'].mean()
solar_savings_pct = 0.206  # 20.6% from analysis
solar_savings_kwh = solar_avg_consumption * solar_savings_pct

# Scale to full customer base (assuming test set is representative)
scaling_factor = 5000 / len(predictions_df)  # Full dataset to test set ratio
full_solar_targets = int(solar_targets * scaling_factor)

annual_kwh_savings = solar_savings_kwh * full_solar_targets * 365
annual_cost_savings = annual_kwh_savings * ELECTRICITY_RATE

program_cost = full_solar_targets * SOLAR_INSTALLATION_COST * 0.3  # 30% subsidy
years_to_roi = program_cost / annual_cost_savings

print(f"\n   Target Customers: {full_solar_targets:,}")
print(f"   Avg Consumption: {solar_avg_consumption:.2f} kWh/day")
print(f"   Expected Savings: {solar_savings_pct*100:.1f}% ({solar_savings_kwh:.2f} kWh/day)")
print(f"\n   Annual Energy Savings: {annual_kwh_savings:,.0f} kWh")
print(f"   Annual Cost Savings: ${annual_cost_savings:,.2f}")
print(f"   Program Cost (30% subsidy): ${program_cost:,.2f}")
print(f"   ROI Period: {years_to_roi:.1f} years")
print(f"   5-Year Net Value: ${annual_cost_savings * 5 - program_cost:,.2f}")

# Energy efficiency program
print("\n5. ROI ANALYSIS - ENERGY EFFICIENCY PROGRAM:")
print("=" * 80)

efficiency_targets = len(high_usage_cluster)
efficiency_avg_consumption = high_usage_cluster['energy_consumption'].mean()
efficiency_savings_pct = 0.20  # 20% reduction target
efficiency_savings_kwh = efficiency_avg_consumption * efficiency_savings_pct

full_efficiency_targets = int(efficiency_targets * scaling_factor)
annual_efficiency_kwh = efficiency_savings_kwh * full_efficiency_targets * 365
annual_efficiency_cost = annual_efficiency_kwh * ELECTRICITY_RATE

program_investment = (full_efficiency_targets * (SMART_THERMOSTAT_COST + ENERGY_AUDIT_COST) + 
                      MONTHLY_PROGRAM_OVERHEAD * 12)
efficiency_roi_years = program_investment / annual_efficiency_cost

print(f"\n   Target Customers: {full_efficiency_targets:,}")
print(f"   Avg Consumption: {efficiency_avg_consumption:.2f} kWh/day")
print(f"   Target Reduction: {efficiency_savings_pct*100:.0f}% ({efficiency_savings_kwh:.2f} kWh/day)")
print(f"\n   Annual Energy Savings: {annual_efficiency_kwh:,.0f} kWh")
print(f"   Annual Cost Savings: ${annual_efficiency_cost:,.2f}")
print(f"   Program Investment: ${program_investment:,.2f}")
print(f"   ROI Period: {efficiency_roi_years:.1f} years")
print(f"   5-Year Net Value: ${annual_efficiency_cost * 5 - program_investment:,.2f}")

# Combined impact
print("\n6. COMBINED PROGRAM IMPACT (5-YEAR PROJECTION):")
print("=" * 80)

total_annual_savings = annual_cost_savings + annual_efficiency_cost
total_investment = program_cost + program_investment
total_5year_value = total_annual_savings * 5 - total_investment
total_roi = total_5year_value / total_investment * 100

print(f"\n   Total Annual Savings: ${total_annual_savings:,.2f}")
print(f"   Total Investment: ${total_investment:,.2f}")
print(f"   5-Year Net Value: ${total_5year_value:,.2f}")
print(f"   ROI: {total_roi:.1f}%")
print(f"\n   Customers Impacted: {full_solar_targets + full_efficiency_targets:,}")
print(f"   Total Energy Saved (Annual): {annual_kwh_savings + annual_efficiency_kwh:,.0f} kWh")
print(f"   CO2 Reduction (Annual): {(annual_kwh_savings + annual_efficiency_kwh) * 0.92 / 2204:.0f} tons")

# Save ROI report
roi_report = {
    'timestamp': datetime.now().isoformat(),
    'solar_program': {
        'target_customers': int(full_solar_targets),
        'annual_savings_kwh': float(annual_kwh_savings),
        'annual_savings_usd': float(annual_cost_savings),
        'program_cost_usd': float(program_cost),
        'roi_years': float(years_to_roi),
        'five_year_net_value': float(annual_cost_savings * 5 - program_cost)
    },
    'efficiency_program': {
        'target_customers': int(full_efficiency_targets),
        'annual_savings_kwh': float(annual_efficiency_kwh),
        'annual_savings_usd': float(annual_efficiency_cost),
        'program_investment_usd': float(program_investment),
        'roi_years': float(efficiency_roi_years),
        'five_year_net_value': float(annual_efficiency_cost * 5 - program_investment)
    },
    'combined_impact': {
        'total_customers': int(full_solar_targets + full_efficiency_targets),
        'total_annual_savings': float(total_annual_savings),
        'total_investment': float(total_investment),
        'five_year_net_value': float(total_5year_value),
        'roi_percentage': float(total_roi),
        'annual_co2_reduction_tons': float((annual_kwh_savings + annual_efficiency_kwh) * 0.92 / 2204)
    }
}

with open('roi_analysis_report.json', 'w') as f:
    json.dump(roi_report, f, indent=2)
print("\n   ✓ Saved: roi_analysis_report.json")

# Visualization
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# 5-year cumulative savings
years = np.arange(1, 6)
solar_cumulative = annual_cost_savings * years - program_cost
efficiency_cumulative = annual_efficiency_cost * years - program_investment
combined_cumulative = total_annual_savings * years - total_investment

ax1 = axes[0, 0]
ax1.plot(years, solar_cumulative / 1e6, marker='o', linewidth=2, label='Solar Program', color='orange')
ax1.plot(years, efficiency_cumulative / 1e6, marker='s', linewidth=2, label='Efficiency Program', color='green')
ax1.plot(years, combined_cumulative / 1e6, marker='^', linewidth=2, label='Combined', color='blue')
ax1.axhline(y=0, color='red', linestyle='--', alpha=0.5)
ax1.set_xlabel('Year', fontsize=11)
ax1.set_ylabel('Net Value ($ Millions)', fontsize=11)
ax1.set_title('5-Year Cumulative ROI Projection', fontsize=13, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Program cost breakdown
ax2 = axes[0, 1]
programs = ['Solar\nProgram', 'Efficiency\nProgram']
costs = [program_cost / 1e6, program_investment / 1e6]
savings_1yr = [annual_cost_savings / 1e6, annual_efficiency_cost / 1e6]
x_pos = np.arange(len(programs))
width = 0.35
ax2.bar(x_pos - width/2, costs, width, label='Investment', color='coral', alpha=0.7)
ax2.bar(x_pos + width/2, savings_1yr, width, label='Annual Savings', color='lightgreen', alpha=0.7)
ax2.set_xticks(x_pos)
ax2.set_xticklabels(programs)
ax2.set_ylabel('Amount ($ Millions)', fontsize=11)
ax2.set_title('Investment vs Annual Savings', fontsize=13, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3, axis='y')

# Customer impact
ax3 = axes[1, 0]
impact_data = {
    'Solar Program': full_solar_targets,
    'Efficiency Program': full_efficiency_targets,
    'Combined': full_solar_targets + full_efficiency_targets
}
colors_impact = ['orange', 'green', 'blue']
ax3.barh(list(impact_data.keys()), list(impact_data.values()), color=colors_impact, alpha=0.7)
ax3.set_xlabel('Number of Customers', fontsize=11)
ax3.set_title('Customer Impact - Program Reach', fontsize=13, fontweight='bold')
ax3.grid(True, alpha=0.3, axis='x')

# Energy & CO2 impact
ax4 = axes[1, 1]
categories = ['Energy Savings\n(MWh/year)', 'CO2 Reduction\n(tons/year)']
values = [
    (annual_kwh_savings + annual_efficiency_kwh) / 1000,
    (annual_kwh_savings + annual_efficiency_kwh) * 0.92 / 2204
]
colors_env = ['#2ecc71', '#3498db']
ax4.bar(categories, values, color=colors_env, alpha=0.7)
ax4.set_ylabel('Amount', fontsize=11)
ax4.set_title('Environmental Impact (Annual)', fontsize=13, fontweight='bold')
ax4.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('roi_business_impact_analysis.png', dpi=150, bbox_inches='tight')
print("   ✓ Saved: roi_business_impact_analysis.png")
plt.close()

print("\n" + "=" * 80)
print("ROI ANALYSIS COMPLETE!")
print("=" * 80)
print("\nKey Takeaway: Combined programs deliver ${:,.0f} net value over 5 years".format(total_5year_value))
print(f"with {total_roi:.0f}% ROI, impacting {full_solar_targets + full_efficiency_targets:,} customers.")
