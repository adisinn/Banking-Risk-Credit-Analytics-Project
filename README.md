# Banking Risk & Credit Analytics Project

A comprehensive banking risk analysis platform with interactive dashboards and risk segmentation models. This project provides executive-level insights into loan portfolios, credit risk assessment, and risk concentration analysis.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Technologies Used](#technologies-used)
- [Dashboard Components](#dashboard-components)
- [Risk Segmentation Model](#risk-segmentation-model)
- [Data Files](#data-files)
- [Documentation](#documentation)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

### 🎯 Core Capabilities

- **Executive Risk Dashboard** - High-level KPI visualization and portfolio analysis
- **Interactive Streamlit Application** - Web-based dashboard with real-time filtering
- **Risk Segmentation Analysis** - Automated rule-based risk classification
- **Credit Risk Assessment** - Risk scoring and expected loss calculation
- **Portfolio Analytics** - Loan concentration and risk distribution analysis
- **Power BI Integration** - Enterprise-ready visualizations with DAX formulas

### 📊 Dashboard Visualizations

- Risk Distribution Charts
- Portfolio Value by Risk Segment
- Risk Score Distributions
- Credit Score vs Loan Amount Analysis
- Risk Concentration Heatmaps
- Customer Risk Ranking Tables
- Age Group Risk Analysis
- Expected Loss Projections

---

## 📁 Project Structure

```
Banking-Risk-Credit-Analytics-Project/
├── streamlit_dashboard.py              # Main Streamlit application
├── executive_risk_dashboard.py         # Python dashboard generator
├── rule_based_risk_segmentation.py     # Risk segmentation logic
├── banking_analysis.py                 # Data analysis utilities
├── test_dashboard.py                   # Dashboard tests
├── diagnose_dashboard.py                # Diagnostic tools
│
├── dataset/
│   └── synthetic_banking_data.csv       # Original dataset (10,000+ records)
├── banking_data_analyzed.csv            # Processed data with analysis
├── banking_data_with_risk_segmentation.csv # Data with risk segments
├── risk_segmentation_summary.csv        # Risk segment statistics
│
├── requirements.txt                     # Python dependencies
├── install_dependencies.bat             # Windows dependency installer
├── run_dashboard.bat                    # Windows batch script to run dashboard
├── run_dashboard_fixed.bat              # Fixed Windows batch script
├── run_dashboard.sh                     # Linux/Mac shell script
│
├── QUICK_START_GUIDE.md                 # Quick implementation guide
├── README_STREAMLIT.md                  # Streamlit-specific documentation
├── DASHBOARD_SETUP.md                   # Dashboard setup instructions
├── POWER_BI_DAX_FORMULAS.md            # Power BI DAX formulas
├── RISK_SEGMENTATION_RULES.md          # Risk segmentation methodology
├── VISUALIZATION_RECOMMENDATIONS.md     # Visualization best practices
├── TROUBLESHOOTING.md                   # Common issues and solutions
└── README.md                            # This file
```

---

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

### Step 1: Clone Repository

```bash
git clone https://github.com/adisinn/Banking-Risk-Credit-Analytics-Project.git
cd Banking-Risk-Credit-Analytics-Project
```

### Step 2: Install Dependencies

**Windows:**
```bash
pip install -r requirements.txt
```

Or use the automated installer:
```bash
install_dependencies.bat
```

**Linux/Mac:**
```bash
pip install -r requirements.txt
```

### Step 3: Verify Installation

```bash
python -c "import streamlit; import pandas; import plotly; print('All dependencies installed!')"
```

---

## ⚡ Quick Start

### Running the Streamlit Dashboard

```bash
streamlit run streamlit_dashboard.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

### Windows Quick Start

Double-click the batch file:
```
run_dashboard_fixed.bat
```

### Generating Executive Dashboards

```bash
python executive_risk_dashboard.py
```

This generates three PNG files:
- `executive_risk_dashboard.png`
- `risk_concentration_dashboard.png`
- `actionable_insights_dashboard.png`

---

## 🛠 Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python 3.8+** | Core programming language |
| **Pandas** | Data manipulation and analysis |
| **NumPy** | Numerical computing |
| **Matplotlib** | Static visualizations |
| **Seaborn** | Statistical data visualization |
| **Plotly** | Interactive charts |
| **Streamlit** | Web application framework |
| **Power BI** | Enterprise analytics (optional) |

---

## 📊 Dashboard Components

### Home Page
- Welcome screen with project overview
- Data loading interface
- Quick navigation to all sections

### Executive Dashboard
**KPI Cards:**
- Total Loan Portfolio
- Portfolio at Risk %
- Average Risk Score
- Expected Loss

**Visualizations:**
- Risk Distribution (Pie Chart)
- Portfolio Value by Risk Segment (Bar Chart)
- Risk Score Distribution (Histogram)
- Credit Score vs Loan Amount (Bubble Chart)
- Risk Concentration Heatmap

### Risk Analysis Section
- Interactive filtering by risk segment, credit score, and risk score
- Summary statistics by risk segment
- Expected loss analysis
- Risk by age group analysis
- Top 20 highest risk customers

### Work Process
- Step-by-step analysis workflow documentation
- Code examples for each analysis step
- Detailed explanations of methodologies

---

## 🎯 Risk Segmentation Model

### Risk Segments

The project implements a rule-based risk segmentation model with the following categories:

| Segment | Criteria |
|---------|----------|
| **Very High Risk** | Risk Score > 80 or Credit Score < 580 |
| **High Risk** | Risk Score 60-80 or Credit Score 580-669 |
| **Medium Risk** | Risk Score 40-59 or Credit Score 670-739 |
| **Low Risk** | Risk Score 20-39 or Credit Score 740-799 |
| **Very Low Risk** | Risk Score < 20 or Credit Score ≥ 800 |

### Risk Scoring Formula

Risk Score is calculated based on:
- Debt-to-Income Ratio (40% weight)
- Credit Score (30% weight)
- Loan-to-Value Ratio (20% weight)
- Employment Status (10% weight)

For detailed methodology, see [RISK_SEGMENTATION_RULES.md](RISK_SEGMENTATION_RULES.md)

---

## 📄 Data Files

### Source Data
- **`dataset/synthetic_banking_data.csv`** - Original dataset with 10,000+ loan records
  - Features: Customer demographics, loan details, credit metrics
  - No PII - fully synthetic data for analysis and testing

### Processed Data
- **`banking_data_analyzed.csv`** - Includes analysis-ready features
- **`banking_data_with_risk_segmentation.csv`** - Includes risk segment assignments
- **`risk_segmentation_summary.csv`** - Aggregate statistics by risk segment

### Data Dictionary

| Column | Description |
|--------|-------------|
| customer_id | Unique customer identifier |
| age | Customer age in years |
| credit_score | Credit score (300-850) |
| loan_amount | Loan amount in dollars |
| loan_term | Loan term in months |
| interest_rate | Interest rate (%) |
| employment_years | Years of employment |
| debt_to_income | Debt-to-income ratio |
| risk_score | Calculated risk score |
| risk_segment | Risk classification |
| expected_loss | Expected loss amount |

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| [QUICK_START_GUIDE.md](QUICK_START_GUIDE.md) | Get started in 5 minutes |
| [README_STREAMLIT.md](README_STREAMLIT.md) | Streamlit app features |
| [DASHBOARD_SETUP.md](DASHBOARD_SETUP.md) | Setup and configuration |
| [POWER_BI_DAX_FORMULAS.md](POWER_BI_DAX_FORMULAS.md) | Power BI implementation |
| [RISK_SEGMENTATION_RULES.md](RISK_SEGMENTATION_RULES.md) | Risk model methodology |
| [VISUALIZATION_RECOMMENDATIONS.md](VISUALIZATION_RECOMMENDATIONS.md) | Best practices |
| [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | Common issues |

---

## 🐛 Troubleshooting

### Issue: "Streamlit command not found"
```bash
# Solution: Install streamlit
pip install streamlit
```

### Issue: Dashboard shows blank pages
See [BLANK_PAGE_FIX.md](BLANK_PAGE_FIX.md) for detailed solutions.

### Issue: ModuleNotFoundError
```bash
# Solution: Install all dependencies
pip install -r requirements.txt
```

### Issue: CSV file not found
Ensure you're running the script from the project root directory:
```bash
cd Banking-Risk-Credit-Analytics-Project
streamlit run streamlit_dashboard.py
```

For more issues, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## 📈 Key Insights

The analytics in this project provide:

1. **Risk Assessment** - Understand portfolio risk distribution
2. **Customer Segmentation** - Identify high-risk customer groups
3. **Loss Prediction** - Estimate expected losses by segment
4. **Portfolio Optimization** - Data-driven portfolio management recommendations
5. **Compliance Reporting** - Executive-ready risk reports

---

## 🔐 Data Security

- All data in this project is **synthetic** and for demonstration purposes only
- No real customer or financial information is included
- Safe for development, testing, and educational use

---

## 📝 License

This project is available for educational and commercial use.

---

## 🤝 Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📧 Support

For issues or questions:
1. Check the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) documentation
2. Review relevant guides in the documentation folder
3. Open an issue on GitHub

---

## 🎓 Use Cases

This project is ideal for:

- **Financial Analysts** - Portfolio risk assessment
- **Credit Risk Teams** - Risk modeling and analysis
- **Data Scientists** - Machine learning feature engineering
- **Students** - Learning banking analytics and visualization
- **Consultants** - Client presentations and reports

---

## 📊 Sample Metrics

With the included synthetic dataset, you can analyze:

- **10,000+** loan records
- **15+** analytical metrics
- **5** risk segment classifications
- **20+** dashboard visualizations
- **Real-time** filtering and analysis

---

## 🚀 Next Steps

1. **Quick Start**: Run `streamlit run streamlit_dashboard.py`
2. **Explore**: Navigate through all dashboard tabs
3. **Customize**: Modify filters and visualizations
4. **Extend**: Add your own data or analysis
5. **Deploy**: Host the dashboard using Streamlit Cloud or other platforms

---

## 📞 Contact

Project Repository: [Banking-Risk-Credit-Analytics-Project](https://github.com/adisinn/Banking-Risk-Credit-Analytics-Project)

---

**Last Updated**: January 2026

**Version**: 1.0.0
