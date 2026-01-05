# Rule-Based Customer Risk Segmentation

## Overview
This document explains the rule-based customer risk segmentation system implemented for the banking dataset. The segmentation uses three key features: **credit_score**, **income**, and **loan_amount**.

## Risk Score Calculation

The risk score (0-100) is calculated using three components:

### 1. Credit Score Component (0-50 points)
- **Excellent (0 points)**: Credit Score ≥ 750
- **Good (10 points)**: Credit Score 700-749
- **Fair (20 points)**: Credit Score 650-699
- **Poor (30 points)**: Credit Score 600-649
- **Very Poor (50 points)**: Credit Score < 600

### 2. Debt-to-Income Ratio Component (0-30 points)
Loan-to-Income Ratio = Loan Amount / Income

- **Very Low (0 points)**: Ratio < 0.3
- **Low (8 points)**: Ratio 0.3-0.49
- **Moderate (15 points)**: Ratio 0.5-0.69
- **High (25 points)**: Ratio 0.7-0.99
- **Very High (30 points)**: Ratio ≥ 1.0

### 3. Income Adequacy Component (0-20 points)
Income Adequacy = Income / Loan Amount

- **Excellent (0 points)**: Income ≥ 2.0 × Loan Amount
- **Good (5 points)**: Income 1.5-1.99 × Loan Amount
- **Fair (10 points)**: Income 1.0-1.49 × Loan Amount
- **Poor (15 points)**: Income 0.7-0.99 × Loan Amount
- **Very Poor (20 points)**: Income < 0.7 × Loan Amount

**Total Risk Score = Credit Risk + DTI Risk + Income Risk (capped at 100)**

## Risk Segmentation Rules

The segmentation uses explicit rules applied in priority order:

### 🟢 LOW RISK
**All conditions must be met:**
- Credit Score ≥ 700
- Loan-to-Income Ratio < 0.5
- Income ≥ 1.5 × Loan Amount

**Characteristics:**
- Excellent credit history
- Low debt burden
- Strong income relative to loan amount

### 🟡 MEDIUM RISK
**Default category for cases that don't meet other criteria:**
- Credit Score 650-699 AND
- Loan-to-Income Ratio 0.5-0.69 AND
- Income 1.0-1.49 × Loan Amount

**Characteristics:**
- Fair to good credit
- Moderate debt burden
- Adequate income

### 🟠 HIGH RISK
**Any of these conditions:**
- Credit Score < 650 OR
- Loan-to-Income Ratio ≥ 0.7

**Characteristics:**
- Poor credit score or high debt burden
- May have adequate income but other risk factors

### 🔴 VERY HIGH RISK
**Any of these conditions:**
- Credit Score < 600 OR
- Loan-to-Income Ratio ≥ 1.0 OR
- Income < 0.7 × Loan Amount

**Characteristics:**
- Very poor credit OR
- Debt exceeds income OR
- Insufficient income to service loan

## Rule Application Priority

Rules are applied in the following order:
1. **LOW RISK** - Checked first (most restrictive)
2. **VERY HIGH RISK** - Checked second (catches critical issues)
3. **HIGH RISK** - Checked third (catches moderate issues)
4. **MEDIUM RISK** - Default for remaining cases

## Example Scenarios

### Example 1: Low Risk Customer
- Credit Score: 750
- Income: $1,500,000
- Loan Amount: $400,000
- Loan-to-Income: 0.27
- Income/Loan: 3.75
- **Result: LOW RISK** ✅

### Example 2: Very High Risk Customer
- Credit Score: 550
- Income: $800,000
- Loan Amount: $1,200,000
- Loan-to-Income: 1.5
- Income/Loan: 0.67
- **Result: VERY HIGH RISK** ❌

### Example 3: Medium Risk Customer
- Credit Score: 680
- Income: $1,200,000
- Loan Amount: $800,000
- Loan-to-Income: 0.67
- Income/Loan: 1.5
- **Result: MEDIUM RISK** ⚠️

## Implementation

The rule-based segmentation is implemented in `rule_based_risk_segmentation.py` with the following functions:

- `calculate_risk_score()`: Calculates numerical risk score (0-100)
- `assign_risk_segment()`: Applies rules to assign risk segment

## Output Files

1. **banking_data_with_risk_segmentation.csv**: Full dataset with risk scores and segments
2. **risk_segmentation_summary.csv**: Summary statistics by risk segment
3. **rule_based_risk_segmentation.png**: Comprehensive visualizations
