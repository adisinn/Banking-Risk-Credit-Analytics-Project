# Power BI DAX Formulas and Logic for Banking Risk Analysis

## Overview
This document contains all DAX measures, calculated columns, and M query logic needed to recreate the banking risk analysis dashboards in Power BI.

---

## 📊 **CALCULATED COLUMNS**

### 1. Risk Score Calculation
```dax
Risk Score = 
VAR CreditScore = 'Banking Data'[credit_score]
VAR Income = 'Banking Data'[income]
VAR LoanAmount = 'Banking Data'[loan_amount]
VAR LoanToIncome = IF(Income > 0, LoanAmount / Income, 999)
VAR IncomeAdequacy = IF(LoanAmount > 0, Income / LoanAmount, 0)

VAR CreditRisk = 
    SWITCH(
        TRUE(),
        CreditScore >= 750, 0,
        CreditScore >= 700, 10,
        CreditScore >= 650, 20,
        CreditScore >= 600, 30,
        50
    )

VAR DTIRisk = 
    SWITCH(
        TRUE(),
        LoanToIncome < 0.3, 0,
        LoanToIncome < 0.5, 8,
        LoanToIncome < 0.7, 15,
        LoanToIncome < 1.0, 25,
        30
    )

VAR IncomeRisk = 
    SWITCH(
        TRUE(),
        IncomeAdequacy >= 2.0, 0,
        IncomeAdequacy >= 1.5, 5,
        IncomeAdequacy >= 1.0, 10,
        IncomeAdequacy >= 0.7, 15,
        20
    )

RETURN MIN(CreditRisk + DTIRisk + IncomeRisk, 100)
```

### 2. Loan-to-Income Ratio
```dax
Loan to Income Ratio = 
DIVIDE(
    'Banking Data'[loan_amount],
    'Banking Data'[income],
    0
)
```

### 3. Risk Segment (Rule-Based)
```dax
Risk Segment = 
VAR CreditScore = 'Banking Data'[credit_score]
VAR Income = 'Banking Data'[income]
VAR LoanAmount = 'Banking Data'[loan_amount]
VAR LoanToIncome = 'Banking Data'[Loan to Income Ratio]

RETURN
    SWITCH(
        TRUE(),
        // LOW RISK: High credit AND low debt AND adequate income
        CreditScore >= 700 && LoanToIncome < 0.5 && Income >= LoanAmount * 1.5, "Low Risk",
        
        // VERY HIGH RISK: Low credit OR very high debt OR insufficient income
        CreditScore < 600 || LoanToIncome >= 1.0 || Income < LoanAmount * 0.7, "Very High Risk",
        
        // HIGH RISK: Poor credit OR high debt
        CreditScore < 650 || LoanToIncome >= 0.7, "High Risk",
        
        // MEDIUM RISK: All other cases
        "Medium Risk"
    )
```

### 4. Expected Loss
```dax
Expected Loss = 
'Banking Data'[loan_amount] * ('Banking Data'[Risk Score] / 100) * 0.1
```

### 5. Age Group
```dax
Age Group = 
SWITCH(
    TRUE(),
    'Banking Data'[age] <= 30, "18-30",
    'Banking Data'[age] <= 40, "31-40",
    'Banking Data'[age] <= 50, "41-50",
    'Banking Data'[age] <= 60, "51-60",
    "60+"
)
```

### 6. Credit Score Bin
```dax
Credit Score Bin = 
SWITCH(
    TRUE(),
    'Banking Data'[credit_score] < 600, "<600",
    'Banking Data'[credit_score] < 650, "600-649",
    'Banking Data'[credit_score] < 700, "650-699",
    'Banking Data'[credit_score] < 750, "700-749",
    "750+"
)
```

### 7. DTI Bin
```dax
DTI Bin = 
SWITCH(
    TRUE(),
    'Banking Data'[Loan to Income Ratio] < 0.5, "<0.5",
    'Banking Data'[Loan to Income Ratio] < 0.7, "0.5-0.7",
    'Banking Data'[Loan to Income Ratio] < 1.0, "0.7-1.0",
    'Banking Data'[Loan to Income Ratio] < 2.0, "1.0-2.0",
    "2.0+"
)
```

---

## 📈 **KEY MEASURES**

### 1. Total Customers
```dax
Total Customers = 
COUNTROWS('Banking Data')
```

### 2. Total Loan Portfolio
```dax
Total Loan Portfolio = 
SUM('Banking Data'[loan_amount])
```

### 3. Portfolio at Risk (PAR)
```dax
Portfolio at Risk = 
CALCULATE(
    SUM('Banking Data'[loan_amount]),
    'Banking Data'[Risk Segment] IN {"High Risk", "Very High Risk"}
)
```

### 4. Portfolio at Risk %
```dax
Portfolio at Risk % = 
DIVIDE(
    [Portfolio at Risk],
    [Total Loan Portfolio],
    0
) * 100
```

### 5. Average Risk Score
```dax
Average Risk Score = 
AVERAGE('Banking Data'[Risk Score])
```

### 6. Total Expected Loss
```dax
Total Expected Loss = 
SUM('Banking Data'[Expected Loss])
```

### 7. Expected Loss %
```dax
Expected Loss % = 
DIVIDE(
    [Total Expected Loss],
    [Total Loan Portfolio],
    0
) * 100
```

### 8. Customers by Risk Segment
```dax
Customers - Low Risk = 
CALCULATE(
    [Total Customers],
    'Banking Data'[Risk Segment] = "Low Risk"
)

Customers - Medium Risk = 
CALCULATE(
    [Total Customers],
    'Banking Data'[Risk Segment] = "Medium Risk"
)

Customers - High Risk = 
CALCULATE(
    [Total Customers],
    'Banking Data'[Risk Segment] = "High Risk"
)

Customers - Very High Risk = 
CALCULATE(
    [Total Customers],
    'Banking Data'[Risk Segment] = "Very High Risk"
)
```

### 9. Portfolio Value by Risk Segment
```dax
Portfolio - Low Risk = 
CALCULATE(
    [Total Loan Portfolio],
    'Banking Data'[Risk Segment] = "Low Risk"
)

Portfolio - Medium Risk = 
CALCULATE(
    [Total Loan Portfolio],
    'Banking Data'[Risk Segment] = "Medium Risk"
)

Portfolio - High Risk = 
CALCULATE(
    [Total Loan Portfolio],
    'Banking Data'[Risk Segment] = "High Risk"
)

Portfolio - Very High Risk = 
CALCULATE(
    [Total Loan Portfolio],
    'Banking Data'[Risk Segment] = "Very High Risk"
)
```

### 10. Average Credit Score by Segment
```dax
Avg Credit Score - Low Risk = 
CALCULATE(
    AVERAGE('Banking Data'[credit_score]),
    'Banking Data'[Risk Segment] = "Low Risk"
)

Avg Credit Score - Medium Risk = 
CALCULATE(
    AVERAGE('Banking Data'[credit_score]),
    'Banking Data'[Risk Segment] = "Medium Risk"
)

Avg Credit Score - High Risk = 
CALCULATE(
    AVERAGE('Banking Data'[credit_score]),
    'Banking Data'[Risk Segment] = "High Risk"
)

Avg Credit Score - Very High Risk = 
CALCULATE(
    AVERAGE('Banking Data'[credit_score]),
    'Banking Data'[Risk Segment] = "Very High Risk"
)
```

### 11. Top 10% Risk Customers Portfolio %
```dax
Top 10% Risk Portfolio % = 
VAR Top10PercentCount = ROUNDUP([Total Customers] * 0.1, 0)
VAR TopRiskCustomers = 
    TOPN(
        Top10PercentCount,
        'Banking Data',
        'Banking Data'[Risk Score],
        DESC
    )
VAR TopRiskPortfolio = 
    SUMX(
        TopRiskCustomers,
        'Banking Data'[loan_amount]
    )
RETURN
    DIVIDE(
        TopRiskPortfolio,
        [Total Loan Portfolio],
        0
    ) * 100
```

### 12. Risk Score Percentiles
```dax
Risk Score - P25 = 
PERCENTILE.INC('Banking Data'[Risk Score], 0.25)

Risk Score - P50 = 
PERCENTILE.INC('Banking Data'[Risk Score], 0.50)

Risk Score - P75 = 
PERCENTILE.INC('Banking Data'[Risk Score], 0.75)

Risk Score - P90 = 
PERCENTILE.INC('Banking Data'[Risk Score], 0.90)
```

### 13. Risk Concentration (Heatmap)
```dax
Portfolio % by Risk Cell = 
VAR CurrentCreditBin = SELECTEDVALUE('Banking Data'[Credit Score Bin])
VAR CurrentDTIBin = SELECTEDVALUE('Banking Data'[DTI Bin])
VAR CellPortfolio = 
    CALCULATE(
        SUM('Banking Data'[loan_amount]),
        'Banking Data'[Credit Score Bin] = CurrentCreditBin,
        'Banking Data'[DTI Bin] = CurrentDTIBin
    )
RETURN
    DIVIDE(
        CellPortfolio,
        [Total Loan Portfolio],
        0
    ) * 100
```

---

## 🎨 **VISUALIZATION MEASURES**

### 1. KPI Card - Total Portfolio (Formatted)
```dax
KPI - Total Portfolio = 
FORMAT([Total Loan Portfolio] / 1000000000, "#,##0.00") & "B"
```

### 2. KPI Card - PAR % (Formatted)
```dax
KPI - PAR % = 
FORMAT([Portfolio at Risk %], "#,##0.0") & "%"
```

### 3. KPI Card - Average Risk Score (Formatted)
```dax
KPI - Avg Risk Score = 
FORMAT([Average Risk Score], "#,##0.0")
```

### 4. KPI Card - Expected Loss (Formatted)
```dax
KPI - Expected Loss = 
FORMAT([Total Expected Loss] / 1000000, "#,##0.0") & "M"
```

### 5. Risk Segment Color (for conditional formatting)
```dax
Risk Segment Color = 
SWITCH(
    SELECTEDVALUE('Banking Data'[Risk Segment]),
    "Low Risk", "#2ecc71",
    "Medium Risk", "#f39c12",
    "High Risk", "#e67e22",
    "Very High Risk", "#e74c3c",
    "#95a5a6"
)
```

---

## 📊 **TABLE MEASURES**

### Customer Risk Summary Table
```dax
Customer Risk Summary = 
VAR SummaryTable = 
    ADDCOLUMNS(
        VALUES('Banking Data'[Risk Segment]),
        "Customer Count", [Total Customers],
        "Portfolio Value", [Total Loan Portfolio],
        "Avg Credit Score", AVERAGE('Banking Data'[credit_score]),
        "Avg Risk Score", [Average Risk Score],
        "Expected Loss", [Total Expected Loss]
    )
RETURN SummaryTable
```

---

## 🔄 **M QUERY (Power Query) LOGIC**

### Load Banking Data
```m
let
    Source = Csv.Document(File.Contents("C:\Path\To\banking_data_with_risk_segmentation.csv"), 
        [Delimiter=",", Columns=14, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers", {
        {"customer_id", Int64.Type},
        {"age", Int64.Type},
        {"income", Int64.Type},
        {"credit_score", Int64.Type},
        {"account_balance", type number},
        {"loan_amount", type number},
        {"loan_status", type text},
        {"transaction_amount", type number},
        {"loan_to_income_ratio", type number},
        {"risk_score", type number},
        {"risk_segment", type text}
    })
in
    #"Changed Type"
```

### Create Risk Segment Table (for slicers)
```m
let
    Source = Table.FromRows({
        {"Low Risk"},
        {"Medium Risk"},
        {"High Risk"},
        {"Very High Risk"}
    }, {"Risk Segment"}),
    #"Added Index" = Table.AddIndexColumn(Source, "Sort Order", 0, 1),
    #"Changed Type" = Table.TransformColumnTypes(#"Added Index", {
        {"Risk Segment", type text},
        {"Sort Order", Int64.Type}
    })
in
    #"Changed Type"
```

---

## 🎯 **VISUALIZATION SETUP**

### 1. Executive Dashboard KPI Cards
**Visual Type:** Card
- **Fields:**
  - [KPI - Total Portfolio]
  - [KPI - PAR %]
  - [KPI - Avg Risk Score]
  - [KPI - Expected Loss]

### 2. Risk Distribution Pie Chart
**Visual Type:** Pie Chart
- **Legend:** Risk Segment
- **Values:** Total Customers
- **Colors:** Use Risk Segment Color measure

### 3. Portfolio by Risk Segment
**Visual Type:** Clustered Bar Chart
- **Axis:** Risk Segment
- **Values:** Portfolio - Low Risk, Portfolio - Medium Risk, Portfolio - High Risk, Portfolio - Very High Risk
- **Format:** Currency, Millions

### 4. Risk Score Distribution
**Visual Type:** Histogram
- **Values:** Risk Score
- **Bins:** 30
- **Reference Line:** Average Risk Score

### 5. Credit Score vs Loan Amount (Bubble)
**Visual Type:** Scatter Chart
- **X-Axis:** loan_amount
- **Y-Axis:** credit_score
- **Size:** Risk Score
- **Legend:** Risk Segment

### 6. Risk Concentration Heatmap
**Visual Type:** Matrix
- **Rows:** Credit Score Bin
- **Columns:** DTI Bin
- **Values:** Portfolio % by Risk Cell
- **Conditional Formatting:** Color scale (Green to Red)

### 7. Expected Loss by Risk Segment
**Visual Type:** Horizontal Bar Chart
- **Axis:** Risk Segment
- **Values:** Total Expected Loss
- **Format:** Currency, Millions

### 8. Top 10% Risk Customers
**Visual Type:** Line Chart
- **X-Axis:** Customer Rank (calculated)
- **Y-Axis:** Cumulative Portfolio %
- **Reference Line:** 10%

---

## 🎨 **CONDITIONAL FORMATTING**

### Risk Segment Colors
1. Select visual with Risk Segment
2. Go to Format → Data colors
3. Use "Risk Segment Color" measure for conditional formatting

### Risk Score Color Scale
1. Select visual with Risk Score
2. Go to Format → Conditional formatting
3. Set gradient:
   - 0-25: Green (#2ecc71)
   - 25-50: Yellow (#f39c12)
   - 50-75: Orange (#e67e22)
   - 75-100: Red (#e74c3c)

---

## 📱 **DASHBOARD LAYOUT**

### Page 1: Executive Summary
- 4 KPI Cards (Top Row)
- Risk Distribution Pie Chart
- Portfolio by Risk Bar Chart
- Risk Score Histogram
- Credit vs Loan Bubble Chart

### Page 2: Risk Concentration
- Risk Concentration Heatmap (Large)
- Top 10% Risk Customers Line Chart
- Expected Loss by Segment Bar Chart

### Page 3: Detailed Analysis
- Customer Risk Summary Table
- Risk Score by Age Group
- Risk Score by Loan Status

---

## 🔧 **TROUBLESHOOTING**

### Common Issues:

1. **Risk Score showing as blank:**
   - Check that all required columns exist (credit_score, income, loan_amount)
   - Verify no division by zero errors

2. **Risk Segment not categorizing correctly:**
   - Ensure calculated column is refreshed
   - Check that Loan to Income Ratio is calculated first

3. **Measures returning incorrect values:**
   - Verify filter context
   - Check for circular dependencies
   - Ensure proper use of CALCULATE()

---

## 📚 **BEST PRACTICES**

1. **Performance:**
   - Use calculated columns for frequently used calculations
   - Use measures for aggregations
   - Avoid calculated columns in large tables when possible

2. **Maintainability:**
   - Name measures clearly
   - Add comments in DAX formulas
   - Group related measures in folders

3. **User Experience:**
   - Add tooltips with explanations
   - Use consistent formatting
   - Include slicers for interactivity

---

## 🚀 **QUICK START CHECKLIST**

- [ ] Load banking data into Power BI
- [ ] Create all calculated columns
- [ ] Create all measures
- [ ] Set up risk segment table for slicers
- [ ] Create visualizations
- [ ] Apply conditional formatting
- [ ] Add tooltips and descriptions
- [ ] Test all filters and slicers
- [ ] Format currency and percentages
- [ ] Set up page layout

---

## 📞 **SUPPORT**

For issues or questions:
1. Check DAX formula syntax
2. Verify data types
3. Review filter context
4. Test measures in DAX Studio
