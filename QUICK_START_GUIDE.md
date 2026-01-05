# Quick Start Guide: Banking Risk Analysis Visualizations

## 📋 Overview
This guide provides a quick reference for creating executive-level banking risk analysis visualizations in both Python and Power BI.

---

## 🐍 **PYTHON IMPLEMENTATION**

### Files Created:
1. **`executive_risk_dashboard.py`** - Main script for creating all dashboards
2. **`rule_based_risk_segmentation.py`** - Risk segmentation logic

### Quick Run:
```bash
# Install dependencies
pip install -r requirements.txt

# Run executive dashboard generator
python executive_risk_dashboard.py
```

### Output Files:
- `executive_risk_dashboard.png` - Main executive summary
- `risk_concentration_dashboard.png` - Risk concentration analysis
- `actionable_insights_dashboard.png` - Actionable insights

### Key Functions:
```python
create_executive_dashboard()      # Main executive dashboard
create_risk_concentration_dashboard()  # Risk concentration analysis
create_actionable_insights_dashboard() # Actionable insights
```

---

## 📊 **POWER BI IMPLEMENTATION**

### Step 1: Load Data
1. Open Power BI Desktop
2. Get Data → Text/CSV
3. Select `banking_data_with_risk_segmentation.csv`

### Step 2: Create Calculated Columns
Copy formulas from `POWER_BI_DAX_FORMULAS.md`:
- Risk Score
- Loan to Income Ratio
- Risk Segment
- Expected Loss
- Age Group
- Credit Score Bin
- DTI Bin

### Step 3: Create Measures
Key measures to create:
- Total Loan Portfolio
- Portfolio at Risk
- Portfolio at Risk %
- Average Risk Score
- Total Expected Loss
- KPI formatted measures

### Step 4: Create Visualizations

#### Executive Dashboard Page:
1. **4 KPI Cards** (Top row)
   - Total Portfolio
   - Portfolio at Risk %
   - Average Risk Score
   - Expected Loss

2. **Risk Distribution** (Pie Chart)
   - Legend: Risk Segment
   - Values: Total Customers

3. **Portfolio by Risk** (Bar Chart)
   - Axis: Risk Segment
   - Values: Portfolio measures by segment

4. **Risk Score Distribution** (Histogram)
   - Values: Risk Score
   - Reference line: Average Risk Score

5. **Credit vs Loan** (Scatter/Bubble)
   - X: loan_amount
   - Y: credit_score
   - Size: Risk Score
   - Legend: Risk Segment

6. **Risk Concentration Heatmap** (Matrix)
   - Rows: Credit Score Bin
   - Columns: DTI Bin
   - Values: Portfolio % by Risk Cell

---

## 🎯 **TOP 10 VISUALIZATIONS FOR MANAGEMENT**

### Must-Have (Priority 1):
1. ✅ **Executive Summary Dashboard** - Single page overview
2. ✅ **Portfolio at Risk (PAR)** - Financial exposure
3. ✅ **Risk Distribution** - Customer segmentation
4. ✅ **Expected Loss** - Financial impact

### Important (Priority 2):
5. ✅ **Risk Concentration Heatmap** - Risk hotspots
6. ✅ **Top 10% Risk Customers** - Focus areas
7. ✅ **Credit Score vs Loan Amount** - Relationship analysis

### Supporting (Priority 3):
8. ✅ **Risk Score Distribution** - Overall profile
9. ✅ **Risk Mitigation Opportunities** - Action items
10. ✅ **Risk by Demographics** - Pattern analysis

---

## 🎨 **DESIGN STANDARDS**

### Color Scheme:
- **Low Risk**: Green (#2ecc71)
- **Medium Risk**: Yellow/Orange (#f39c12)
- **High Risk**: Orange (#e67e22)
- **Very High Risk**: Red (#e74c3c)

### Formatting:
- **Currency**: $X.XXM or $X.XXB
- **Percentages**: X.X%
- **Risk Scores**: X.X (0-100 scale)

### Typography:
- **Titles**: Bold, 14-16pt
- **Labels**: 11-12pt
- **Data Labels**: 10pt, bold

---

## 📈 **KEY METRICS TO TRACK**

### Critical KPIs:
1. **Portfolio at Risk %**: % of portfolio in High/Very High Risk
2. **Average Risk Score**: Overall portfolio health (0-100)
3. **Expected Loss**: Potential financial impact ($)
4. **Risk Concentration**: Top 10% customers' share

### Supporting Metrics:
- Customer count by risk segment
- Average credit score by segment
- Loan-to-income ratios
- Default rates (if available)

---

## 🔄 **WORKFLOW**

### Python Workflow:
```
1. Load data → 2. Calculate risk scores → 3. Segment customers → 
4. Generate visualizations → 5. Export results
```

### Power BI Workflow:
```
1. Load data → 2. Create calculated columns → 3. Create measures → 
4. Build visualizations → 5. Format and publish
```

---

## 📝 **PRESENTATION CHECKLIST**

Before presenting to management:
- [ ] All charts use consistent colors
- [ ] Dollar amounts clearly labeled
- [ ] Percentages shown with counts
- [ ] Key thresholds marked
- [ ] Charts readable without zooming
- [ ] Each chart has clear title
- [ ] Action items identified
- [ ] Benchmarks/targets included

---

## 🚀 **QUICK REFERENCE**

### Python:
```python
# Run all dashboards
python executive_risk_dashboard.py

# Run risk segmentation only
python rule_based_risk_segmentation.py
```

### Power BI DAX:
```dax
// Key measure template
Measure Name = 
CALCULATE(
    [Base Measure],
    FILTER(
        'Banking Data',
        'Banking Data'[Risk Segment] = "Very High Risk"
    )
)
```

### Common Calculations:
- **Portfolio at Risk**: Sum of loans in High/Very High Risk
- **Expected Loss**: Loan Amount × (Risk Score/100) × Loss Rate
- **Risk Score**: Credit Risk + DTI Risk + Income Risk

---

## 📚 **DOCUMENTATION FILES**

1. **VISUALIZATION_RECOMMENDATIONS.md** - Detailed visualization guide
2. **POWER_BI_DAX_FORMULAS.md** - All DAX formulas
3. **RISK_SEGMENTATION_RULES.md** - Risk segmentation logic
4. **QUICK_START_GUIDE.md** - This file

---

## 💡 **TIPS FOR SUCCESS**

1. **Start Simple**: Begin with executive dashboard, then add details
2. **Tell a Story**: Each visualization should support a narrative
3. **Focus on Impact**: Always show $ amounts, not just percentages
4. **Be Actionable**: Every insight should lead to a decision
5. **Keep it Clean**: One key message per chart

---

## 🔧 **TROUBLESHOOTING**

### Python Issues:
- **Import errors**: Run `pip install -r requirements.txt`
- **File not found**: Check file paths
- **Memory issues**: Reduce sample size for large datasets

### Power BI Issues:
- **Blank measures**: Check filter context
- **Wrong calculations**: Verify DAX syntax
- **Performance**: Use calculated columns for static values

---

## 📞 **NEXT STEPS**

1. ✅ Review generated visualizations
2. ✅ Customize colors/branding
3. ✅ Add company-specific benchmarks
4. ✅ Set up automated refresh
5. ✅ Create presentation template

---

## 📊 **EXAMPLE OUTPUT**

After running the scripts, you'll have:
- 3 comprehensive dashboard images
- CSV files with risk scores and segments
- Summary statistics
- Ready-to-use Power BI formulas

All files are ready for executive presentation!
