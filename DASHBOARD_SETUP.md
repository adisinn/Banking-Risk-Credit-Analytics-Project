# Dashboard Setup Guide

## 🚀 Quick Start

### Option 1: Using Batch File (Windows)
```bash
run_dashboard.bat
```

### Option 2: Using Shell Script (Linux/Mac)
```bash
chmod +x run_dashboard.sh
./run_dashboard.sh
```

### Option 3: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run streamlit_dashboard.py
```

## 📋 Prerequisites

- Python 3.8 or higher
- Required packages (will be installed automatically):
  - streamlit
  - pandas
  - numpy
  - matplotlib
  - seaborn
  - plotly

## 🎯 Dashboard Features

### 1. Home Page
- Welcome screen
- Data loading interface
- Navigation menu

### 2. Executive Dashboard
- **4 KPI Cards**:
  - Total Loan Portfolio
  - Portfolio at Risk %
  - Average Risk Score
  - Expected Loss
- **5 Interactive Visualizations**:
  - Risk Distribution (Pie Chart)
  - Portfolio Value by Risk Segment
  - Risk Score Distribution
  - Credit Score vs Loan Amount
  - Risk Concentration Heatmap

### 3. Risk Analysis
- Interactive filters
- Summary statistics
- Expected loss analysis
- Top risk customers table

### 4. Work Process
- Complete workflow documentation
- Step-by-step guide
- Code examples
- Process flow diagram

### 5. Data Explorer
- Advanced filtering
- Customizable columns
- Data export functionality

## 📁 Required Files

The dashboard expects one of these files:
- `banking_data_with_risk_segmentation.csv` (preferred - already processed)
- `dataset/synthetic_banking_data.csv` (will calculate risk scores automatically)

## 🔧 Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: File not found
**Solution**: Ensure data files are in the correct location:
- `banking_data_with_risk_segmentation.csv` in root directory
- OR `dataset/synthetic_banking_data.csv` in dataset folder

### Issue: Dashboard won't start
**Solution**: Check Python version
```bash
python --version  # Should be 3.8+
```

### Issue: Port already in use
**Solution**: Use different port
```bash
streamlit run streamlit_dashboard.py --server.port 8502
```

## 🌐 Accessing the Dashboard

Once started, the dashboard will be available at:
- **Local**: http://localhost:8501
- **Network**: http://your-ip-address:8501

## 📊 Usage Tips

1. **Start at Home**: Load data from the Home page first
2. **Use Filters**: Apply sidebar filters to focus analysis
3. **Explore**: Use Data Explorer for detailed investigation
4. **Review Process**: Check Work Process page for methodology

## 🎨 Customization

### Change Colors
Edit the color scheme in `streamlit_dashboard.py`:
```python
colors = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
```

### Add Metrics
Add new KPI cards in the Executive Dashboard section

### Modify Filters
Add additional filters in the Risk Analysis section

## 🚀 Deployment Options

### Local Development
```bash
streamlit run streamlit_dashboard.py
```

### Streamlit Cloud
1. Push to GitHub
2. Connect at share.streamlit.io
3. Deploy!

### Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "streamlit_dashboard.py"]
```

## 📚 Related Documentation

- [Streamlit README](README_STREAMLIT.md) - Detailed dashboard documentation
- [Visualization Guide](VISUALIZATION_RECOMMENDATIONS.md) - Visualization best practices
- [Power BI Formulas](POWER_BI_DAX_FORMULAS.md) - Power BI implementation
- [Quick Start Guide](QUICK_START_GUIDE.md) - General quick reference

## ✅ Checklist

Before running:
- [ ] Python 3.8+ installed
- [ ] Data file exists
- [ ] Dependencies installed
- [ ] Port 8501 available

After running:
- [ ] Dashboard loads successfully
- [ ] Data displays correctly
- [ ] All visualizations render
- [ ] Filters work properly

---

**Ready to go!** 🎉
