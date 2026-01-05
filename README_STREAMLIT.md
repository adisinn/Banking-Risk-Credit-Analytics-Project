# Streamlit Banking Risk Analysis Dashboard

## 🚀 Quick Start

### Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Run the Streamlit app:
```bash
streamlit run streamlit_dashboard.py
```

3. The dashboard will open automatically in your browser at `http://localhost:8501`

## 📊 Features

### 1. **Home Page** 🏠
- Welcome screen with dashboard overview
- Data loading interface
- Quick navigation to all sections

### 2. **Executive Dashboard** 📈
- **KPI Cards**: 
  - Total Loan Portfolio
  - Portfolio at Risk %
  - Average Risk Score
  - Expected Loss
- **Visualizations**:
  - Risk Distribution (Pie Chart)
  - Portfolio Value by Risk Segment (Bar Chart)
  - Risk Score Distribution (Histogram)
  - Credit Score vs Loan Amount (Bubble Chart)
  - Risk Concentration Heatmap

### 3. **Risk Analysis** 🎯
- Interactive filters for risk segments, credit scores, and risk scores
- Summary statistics by risk segment
- Expected loss analysis
- Risk by age group
- Top 20 highest risk customers table

### 4. **Work Process** 📋
- Complete step-by-step documentation of the analysis workflow
- Code examples for each step
- Process flow diagram
- Detailed explanations of:
  - Data loading
  - Data cleaning
  - EDA
  - Risk score calculation
  - Risk segmentation
  - Default rate calculation
  - Portfolio analysis
  - Visualization creation
  - Export results

### 5. **Data Explorer** 🔍
- Advanced filtering options:
  - Risk segments
  - Loan status
  - Age range
  - Income range
- Customizable column selection
- Interactive data table
- Download filtered data as CSV
- Summary statistics

## 🎨 Dashboard Features

### Interactive Elements
- **Filters**: Sidebar filters for all analysis pages
- **Real-time Updates**: Visualizations update based on filters
- **Responsive Design**: Works on different screen sizes
- **Export Functionality**: Download filtered data

### Visualizations
- **Plotly Charts**: Interactive, zoomable, and hover-enabled
- **Color Coding**: Consistent color scheme across all charts
  - Low Risk: Green (#2ecc71)
  - Medium Risk: Yellow/Orange (#f39c12)
  - High Risk: Orange (#e67e22)
  - Very High Risk: Red (#e74c3c)

## 📁 File Structure

```
dataproject/
├── streamlit_dashboard.py          # Main Streamlit app
├── banking_data_with_risk_segmentation.csv  # Processed data
├── dataset/
│   └── synthetic_banking_data.csv  # Original data
├── requirements.txt                 # Python dependencies
└── README_STREAMLIT.md             # This file
```

## 🔧 Configuration

### Customization

You can customize the dashboard by:

1. **Colors**: Modify the color scheme in the visualization sections
2. **Metrics**: Add or remove KPI cards
3. **Filters**: Add additional filter options
4. **Layout**: Adjust column widths and arrangements

### Data Source

The dashboard expects one of these files:
- `banking_data_with_risk_segmentation.csv` (preferred)
- `dataset/synthetic_banking_data.csv` (will calculate risk scores automatically)

## 🚀 Deployment

### Local Deployment
```bash
streamlit run streamlit_dashboard.py
```

### Streamlit Cloud Deployment
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Deploy!

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "streamlit_dashboard.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## 📊 Usage Tips

1. **Start at Home**: Load data from the Home page first
2. **Use Filters**: Apply filters in the sidebar to focus on specific segments
3. **Explore Data**: Use the Data Explorer for detailed analysis
4. **Review Process**: Check the Work Process page to understand the methodology

## 🐛 Troubleshooting

### Data Not Loading
- Ensure `banking_data_with_risk_segmentation.csv` exists
- Or ensure `dataset/synthetic_banking_data.csv` exists
- Check file paths are correct

### Import Errors
- Run `pip install -r requirements.txt` to install all dependencies
- Ensure Python version is 3.8+

### Performance Issues
- The dashboard samples data for large scatter plots (>2000 points)
- Consider reducing data size for very large datasets

## 📚 Related Documentation

- [Visualization Recommendations](VISUALIZATION_RECOMMENDATIONS.md)
- [Power BI DAX Formulas](POWER_BI_DAX_FORMULAS.md)
- [Risk Segmentation Rules](RISK_SEGMENTATION_RULES.md)
- [Quick Start Guide](QUICK_START_GUIDE.md)

## 🎯 Next Steps

1. Customize the dashboard for your specific needs
2. Add additional metrics or visualizations
3. Connect to live data sources
4. Deploy to production environment
5. Set up automated data refresh

## 💡 Tips for Best Experience

- Use wide screen layout for better visualization viewing
- Apply filters gradually to see their impact
- Export filtered data for further analysis
- Review the Work Process page to understand methodology

---

**Built with Streamlit** 🚀 | **Banking Risk Analysis Dashboard**
