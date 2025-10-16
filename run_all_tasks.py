"""
PowerNova Energy Optimization - Master Execution Script
Runs all capstone tasks sequentially
"""
import subprocess
import sys
from pathlib import Path

def run_task(script_name, task_name):
    """Run a Python script and report status"""
    print("\n" + "=" * 80)
    print(f"RUNNING: {task_name}")
    print("=" * 80)
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
        print(f"✅ {task_name} - COMPLETE")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {task_name} - FAILED")
        print(f"Error: {e.stderr}")
        return False

def main():
    """Execute all capstone tasks"""
    print("\n" + "=" * 80)
    print("POWERNOVA ENERGY OPTIMIZATION - CAPSTONE PROJECT")
    print("Running All Tasks Sequentially")
    print("=" * 80)
    
    tasks = [
        ("task1_eda.py", "Task 1: EDA & Feature Engineering"),
        ("task2_models.py", "Task 2: Model Development"),
        ("task3_deployment.py", "Task 3: Model Deployment"),
        ("task4_insights.py", "Task 4: Insights & Recommendations")
    ]
    
    results = []
    for script, name in tasks:
        success = run_task(script, name)
        results.append((name, success))
        
        if not success:
            print(f"\n❌ Execution stopped at {name}")
            break
    
    # Summary
    print("\n" + "=" * 80)
    print("EXECUTION SUMMARY")
    print("=" * 80)
    
    for name, success in results:
        status = "✅ COMPLETE" if success else "❌ FAILED"
        print(f"{status} - {name}")
    
    all_success = all(success for _, success in results)
    
    if all_success:
        print("\n" + "=" * 80)
        print("🎉 ALL TASKS COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        print(f"\nGenerated Files:")
        print("  📊 Data: featurized_data.csv, production_predictions.csv")
        print("  🤖 Models: consumption_model.pkl, cluster_model.pkl")
        print("  📈 Visualizations: *.png files")
        print("  📄 Reports: insights_report.txt, insights.json")
        print("\nNext Steps:")
        print("  1. Review CAPSTONE_SUMMARY.md for comprehensive overview")
        print("  2. Check insights_report.txt for business recommendations")
        print("  3. View PNG files for visualizations")
        print("  4. Explore production_predictions.csv for predictions")
    else:
        print("\n⚠️  Some tasks failed. Please check error messages above.")
    
    return all_success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
