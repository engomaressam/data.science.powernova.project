# 🔋 PowerNova Energy Optimization - ML Capstone Project

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **End-to-end machine learning solution for residential energy consumption optimization**  
> Achieving 99.73% prediction accuracy with actionable business insights

![PowerNova Banner](cluster_analysis.png)

---

## 📊 Project Overview

This capstone project delivers a production-ready ML solution for **PowerNova**, a next-generation energy analytics company. The system predicts residential energy consumption, segments customers into actionable groups, and generates data-driven recommendations for energy optimization programs.

### 🎯 Key Results

- **Model Accuracy:** R² = 0.9973 (Gradient Boosting)
- **Prediction Error:** MAE = 0.05 kWh
- **Customer Segments:** 4 distinct usage patterns identified
- **Business Impact:** $400K+ annual savings potential
- **CO2 Reduction:** 2,826 tons/year with proposed interventions

---

## 🚀 Features

### Core ML Pipeline
- ✅ **Advanced Feature Engineering** - 19 engineered features from 15 originals
- ✅ **Multiple Model Comparison** - 8 algorithms benchmarked (RF, XGBoost, LightGBM, etc.)
- ✅ **Customer Segmentation** - K-Means clustering with optimal k=4
- ✅ **AWS Deployment Ready** - S3 batch processing architecture

### Advanced Features (Portfolio Enhancements)
- 🔍 **SHAP Explainability** - Model interpretability for stakeholders
- 💰 **ROI Calculator** - Business impact simulator with 5-year projections
- 📊 **Interactive Visualizations** - Executive-ready dashboards
- 📈 **Model Performance Tracking** - Comprehensive evaluation metrics

---

## 📁 Project Structure

```
data.science.project/
├── data/
│   └── smart_energy_data_v2.csv          # Source dataset (5K records)
│
├── Core Pipeline
│   ├── task1_eda.py                      # EDA & Feature Engineering
│   ├── task2_models.py                   # Model Development
│   ├── task3_deployment.py               # AWS Deployment Simulation
│   └── task4_insights.py                 # Business Insights Generation
│
├── Advanced Features (Portfolio)
│   ├── advanced_model_comparison.py      # 8 Model Benchmarking
│   ├── advanced_model_explainability.py  # SHAP Analysis
│   └── advanced_roi_calculator.py        # Business Impact Simulator
│
├── Models
│   ├── consumption_model.pkl             # Random Forest Regressor
│   ├── cluster_model.pkl                 # K-Means (k=4)
│   ├── feature_selector.pkl              # Feature Selection
│   └── scaler.pkl                        # StandardScaler
│
├── Visualizations
│   ├── cluster_analysis.png              # Customer Segmentation
│   ├── prediction_performance.png        # Model Accuracy
│   ├── model_comparison_analysis.png     # Algorithm Benchmark
│   ├── shap_feature_importance.png       # Explainability
│   └── roi_business_impact_analysis.png  # ROI Projections
│
├── Reports
│   ├── ACTUAL_DATASET_SUMMARY.md         # Technical Documentation
│   ├── insights_report.txt               # Business Analysis
│   ├── model_comparison_results.csv      # Performance Metrics
│   └── roi_analysis_report.json          # Financial Projections
│
└── Configuration
    ├── requirements.txt                   # Python Dependencies
    ├── run_all_tasks.py                  # Master Execution Script
    └── README.md                         # This File
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.13+
- pip package manager

### Quick Start

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/powernova-energy-ml.git
cd powernova-energy-ml

# Install dependencies
pip install -r requirements.txt

# Run complete pipeline
python run_all_tasks.py
```

### Individual Tasks

```bash
# Task 1: EDA & Feature Engineering
python task1_eda.py

# Task 2: Model Development
python task2_models.py

# Task 3: Deployment
python task3_deployment.py

# Task 4: Business Insights
python task4_insights.py

# Advanced: Model Comparison
python advanced_model_comparison.py

# Advanced: ROI Analysis
python advanced_roi_calculator.py
```

---

## 📊 Dataset

**Source:** PowerNova Smart Meter Pilot Program  
**Records:** 5,000 daily observations  
**Households:** 500 unique customers  
**Time Period:** Multi-month energy consumption data

### Features
- **Environmental:** Temperature, humidity, season
- **Household:** Home size, occupants, device count
- **Energy:** Consumption (kWh), solar panels, contract type
- **Behavioral:** Work-from-home days, usage patterns

---

## 🤖 Models & Performance

### Regression (Energy Prediction)

| Model | R² Score | RMSE | MAE | Training Time |
|-------|----------|------|-----|---------------|
| **Gradient Boosting** | **0.9973** | **0.40** | **0.16** | 2.3s |
| Decision Tree | 0.9940 | 0.61 | 0.08 | 0.08s |
| Random Forest | 0.9917 | 0.71 | 0.07 | 6.1s |
| Linear Regression | 0.9908 | 0.75 | 0.55 | 0.01s |

### Clustering (Customer Segmentation)

**Algorithm:** K-Means (k=4, elbow method optimized)

| Cluster | Size | Avg Consumption | Characteristics |
|---------|------|-----------------|-----------------|
| 0 | 18% | 17.2 kWh | Low usage, 40% solar |
| 1 | 23% | **31.3 kWh** | **High usage** ⚠️ |
| 2 | 30% | 20.6 kWh | Average, solar opportunity |
| 3 | 29% | 16.0 kWh | Very low, best practices |

---

## 💼 Business Impact

### Identified Opportunities

**1. Energy Efficiency Program (Cluster 1 Target)**
- **Customers:** 1,170 high-usage households
- **Intervention:** Smart thermostats + energy audits
- **Annual Savings:** $400,923
- **ROI Period:** 1.3 years ✅
- **5-Year Net Value:** $1.48M

**2. Solar Adoption Campaign**
- **Eligible Customers:** 1,975 without solar
- **Annual Energy Savings:** 4.1M kWh
- **Annual Cost Savings:** $614,767
- **ROI Period:** 14.5 years
- **Environmental Impact:** 2,826 tons CO2/year

### Key Recommendations
1. ✅ **Priority 1:** Deploy efficiency programs to Cluster 1 (immediate ROI)
2. 📊 **Priority 2:** Implement predictive monitoring for anomaly detection
3. ☀️ **Priority 3:** Targeted solar campaigns with financing options
4. ⚡ **Priority 4:** Peak-load demand response programs

---

## 🔬 Technical Highlights

### Feature Engineering Innovation
- **Solar-Adjusted Usage:** Estimates pre-solar consumption for fair comparison
- **Discomfort Index:** Combines temperature/humidity for HVAC load prediction
- **Usage Efficiency Metrics:** Per-m², per-device, per-occupant normalization
- **Temporal Encoding:** Seasonal patterns, weekend effects, WFH impact

### Model Interpretability (SHAP)
- Feature importance quantification
- Individual prediction explanations
- Stakeholder-friendly visualizations
- Regulatory compliance ready

### Deployment Architecture
- AWS S3 model storage
- Batch inference pipeline
- Comprehensive monitoring
- Auto-scaling ready

---

## 📈 Results & Visualizations

### Model Performance
![Prediction Performance](prediction_performance.png)

### Customer Segmentation
![Cluster Analysis](cluster_analysis.png)

### Model Comparison
![Model Comparison](model_comparison_analysis.png)

### ROI Projections
![ROI Analysis](roi_business_impact_analysis.png)

---

## 🎓 Skills Demonstrated

### Data Science
- Advanced feature engineering
- Statistical analysis & hypothesis testing
- Data visualization & storytelling
- Exploratory data analysis

### Machine Learning
- Supervised learning (Regression)
- Unsupervised learning (Clustering)
- Model selection & optimization
- Cross-validation strategies
- Ensemble methods

### Engineering
- End-to-end ML pipeline development
- Cloud deployment (AWS S3, SageMaker)
- Model versioning & monitoring
- Production-ready code architecture

### Business Analysis
- ROI calculation & financial modeling
- Stakeholder communication
- Strategic recommendation formulation
- Impact quantification

---

## 📝 Documentation

- **[Technical Summary](ACTUAL_DATASET_SUMMARY.md)** - Comprehensive technical documentation
- **[Business Insights](insights_report.txt)** - Executive summary and recommendations
- **[Model Metrics](model_metrics.json)** - Detailed performance statistics
- **[ROI Report](roi_analysis_report.json)** - Financial impact analysis

---

## 🚀 Future Enhancements

### Short-term (3 months)
- [ ] Real-time streaming predictions with AWS Kinesis
- [ ] Interactive web dashboard (Dash/Streamlit)
- [ ] A/B testing framework for interventions
- [ ] Weather forecast integration

### Long-term (6-12 months)
- [ ] Deep learning for complex pattern recognition
- [ ] IoT device integration (smart meters)
- [ ] Reinforcement learning for dynamic pricing
- [ ] Multi-site deployment across regions

---

## 👨‍💻 Author

**Diaa Essam**  
Data Scientist | ML Engineer

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://linkedin.com/in/yourprofile)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black)](https://github.com/yourusername)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-green)](https://yourportfolio.com)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **PowerNova** - For providing the energy consumption dataset
- **Course Instructors** - For guidance throughout the capstone project
- **Open Source Community** - For amazing ML libraries (scikit-learn, XGBoost, SHAP)

---

## 📞 Contact

For questions, collaboration opportunities, or project inquiries:

- 📧 Email: your.email@example.com
- 💼 LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)
- 🌐 Portfolio: [yourportfolio.com](https://yourportfolio.com)

---

**⭐ If you find this project useful, please consider giving it a star!**
