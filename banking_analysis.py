"""
Banking Dataset Analysis
This script performs:
1. Data loading
2. Data cleaning
3. Exploratory Data Analysis (EDA)
4. Loan default rate calculation
5. Customer risk segmentation
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# ============================================================================
# 1. LOAD BANKING DATASET
# ============================================================================

print("=" * 80)
print("STEP 1: LOADING BANKING DATASET")
print("=" * 80)

df = pd.read_csv('dataset/synthetic_banking_data.csv')
print(f"\nDataset loaded successfully!")
print(f"Shape: {df.shape}")
print(f"\nFirst few rows:")
print(df.head())
print(f"\nColumn names: {df.columns.tolist()}")
print(f"\nData types:")
print(df.dtypes)
print(f"\nBasic statistics:")
print(df.describe())

# ============================================================================
# 2. DATA CLEANING
# ============================================================================

print("\n" + "=" * 80)
print("STEP 2: DATA CLEANING")
print("=" * 80)

# Store original shape
original_shape = df.shape
print(f"\nOriginal dataset shape: {original_shape}")

# Check for missing values
print("\nMissing values:")
missing_values = df.isnull().sum()
print(missing_values[missing_values > 0] if missing_values.sum() > 0 else "No missing values found!")

# Check for duplicates
duplicates = df.duplicated().sum()
print(f"\nDuplicate rows: {duplicates}")
if duplicates > 0:
    df = df.drop_duplicates()
    print(f"Removed {duplicates} duplicate rows")

# Check for invalid values
print("\nChecking for invalid values:")

# Age validation (should be reasonable, e.g., 18-100)
invalid_age = df[(df['age'] < 18) | (df['age'] > 100)]
print(f"Invalid age values (< 18 or > 100): {len(invalid_age)}")
if len(invalid_age) > 0:
    df = df[(df['age'] >= 18) & (df['age'] <= 100)]
    print(f"Removed {len(invalid_age)} rows with invalid age")

# Income validation (should be positive)
invalid_income = df[df['income'] < 0]
print(f"Negative income values: {len(invalid_income)}")
if len(invalid_income) > 0:
    df = df[df['income'] >= 0]

# Credit score validation (typically 300-850)
invalid_credit = df[(df['credit_score'] < 300) | (df['credit_score'] > 850)]
print(f"Invalid credit scores (< 300 or > 850): {len(invalid_credit)}")
if len(invalid_credit) > 0:
    df = df[(df['credit_score'] >= 300) & (df['credit_score'] <= 850)]

# Account balance validation (can be negative for overdrafts, but let's check extremes)
extreme_balance = df[abs(df['account_balance']) > 1e10]
print(f"Extreme account balance values: {len(extreme_balance)}")

# Loan amount validation (should be positive)
invalid_loan = df[df['loan_amount'] < 0]
print(f"Negative loan amounts: {len(invalid_loan)}")
if len(invalid_loan) > 0:
    df = df[df['loan_amount'] >= 0]

# Check loan_status values
print(f"\nLoan status distribution:")
print(df['loan_status'].value_counts())

# Clean loan_status (remove extra spaces, standardize)
df['loan_status'] = df['loan_status'].str.strip()

print(f"\nAfter cleaning - Dataset shape: {df.shape}")
print(f"Rows removed: {original_shape[0] - df.shape[0]}")

# ============================================================================
# 3. EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================================

print("\n" + "=" * 80)
print("STEP 3: EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 80)

# 3.1 Summary Statistics
print("\n3.1 Summary Statistics:")
print(df.describe())

# 3.2 Categorical Analysis
print("\n3.2 Loan Status Distribution:")
loan_status_counts = df['loan_status'].value_counts()
print(loan_status_counts)
print(f"\nLoan Status Percentages:")
print(df['loan_status'].value_counts(normalize=True) * 100)

# 3.3 Numerical Feature Distributions
print("\n3.3 Numerical Feature Analysis:")

# Create derived features for better analysis
df['debt_to_income_ratio'] = df['loan_amount'] / (df['income'] + 1)  # +1 to avoid division by zero
df['loan_to_balance_ratio'] = df['loan_amount'] / (df['account_balance'].abs() + 1)
df['age_group'] = pd.cut(df['age'], bins=[0, 30, 40, 50, 60, 100], 
                         labels=['18-30', '31-40', '41-50', '51-60', '60+'])

print("\nAge Group Distribution:")
print(df['age_group'].value_counts().sort_index())

# 3.4 Correlation Analysis
print("\n3.4 Correlation Matrix:")
numeric_cols = ['age', 'income', 'credit_score', 'account_balance', 
                'loan_amount', 'transaction_amount', 'debt_to_income_ratio']
correlation_matrix = df[numeric_cols].corr()
print(correlation_matrix)

# 3.5 Visualizations
print("\n3.5 Generating Visualizations...")

# Create a figure with multiple subplots
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('Exploratory Data Analysis - Banking Dataset', fontsize=16, fontweight='bold')

# 1. Loan Status Distribution
axes[0, 0].bar(loan_status_counts.index, loan_status_counts.values, color=['#2ecc71', '#e74c3c', '#f39c12'])
axes[0, 0].set_title('Loan Status Distribution', fontweight='bold')
axes[0, 0].set_xlabel('Loan Status')
axes[0, 0].set_ylabel('Count')
axes[0, 0].tick_params(axis='x', rotation=45)

# 2. Age Distribution
axes[0, 1].hist(df['age'], bins=30, color='skyblue', edgecolor='black')
axes[0, 1].set_title('Age Distribution', fontweight='bold')
axes[0, 1].set_xlabel('Age')
axes[0, 1].set_ylabel('Frequency')

# 3. Credit Score Distribution
axes[0, 2].hist(df['credit_score'], bins=30, color='lightgreen', edgecolor='black')
axes[0, 2].set_title('Credit Score Distribution', fontweight='bold')
axes[0, 2].set_xlabel('Credit Score')
axes[0, 2].set_ylabel('Frequency')

# 4. Income vs Loan Amount (scatter)
axes[1, 0].scatter(df['income'], df['loan_amount'], alpha=0.5, s=10, color='purple')
axes[1, 0].set_title('Income vs Loan Amount', fontweight='bold')
axes[1, 0].set_xlabel('Income')
axes[1, 0].set_ylabel('Loan Amount')

# 5. Credit Score by Loan Status (box plot)
loan_statuses = df['loan_status'].unique()
box_data = [df[df['loan_status'] == status]['credit_score'].values for status in loan_statuses]
axes[1, 1].boxplot(box_data, labels=loan_statuses)
axes[1, 1].set_title('Credit Score by Loan Status', fontweight='bold')
axes[1, 1].set_xlabel('Loan Status')
axes[1, 1].set_ylabel('Credit Score')
axes[1, 1].tick_params(axis='x', rotation=45)

# 6. Correlation Heatmap
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, ax=axes[1, 2], square=True)
axes[1, 2].set_title('Correlation Heatmap', fontweight='bold')

plt.tight_layout()
plt.savefig('eda_visualizations.png', dpi=300, bbox_inches='tight')
print("Visualizations saved to 'eda_visualizations.png'")

# Additional detailed analysis
print("\n3.6 Detailed Analysis by Loan Status:")
for status in df['loan_status'].unique():
    status_df = df[df['loan_status'] == status]
    print(f"\n{status}:")
    print(f"  Count: {len(status_df)}")
    print(f"  Avg Credit Score: {status_df['credit_score'].mean():.2f}")
    print(f"  Avg Income: {status_df['income'].mean():.2f}")
    print(f"  Avg Loan Amount: {status_df['loan_amount'].mean():.2f}")
    print(f"  Avg Age: {status_df['age'].mean():.2f}")

# ============================================================================
# 4. CALCULATE LOAN DEFAULT RATE
# ============================================================================

print("\n" + "=" * 80)
print("STEP 4: LOAN DEFAULT RATE CALCULATION")
print("=" * 80)

# Assuming 'Closed' status might indicate default, or we need to define default criteria
# For this analysis, we'll consider:
# - 'Rejected' loans are not defaults (they were never approved)
# - 'Closed' loans might be defaults (paid off or defaulted)
# - 'Approved' loans that are still active

# Let's check what 'Closed' means - typically it could mean:
# 1. Loan was paid off successfully
# 2. Loan defaulted and was closed
# For this analysis, we'll use credit score and other factors to identify defaults

# Define default criteria:
# - Low credit score (< 600) with 'Closed' status might indicate default
# - Or we can use a more comprehensive approach

# For simplicity, let's calculate default rate based on:
# Option 1: If 'Closed' status with low credit score indicates default
# Option 2: Calculate based on risk indicators

# Let's create a default indicator
# Assuming loans with 'Closed' status and credit_score < 600 are defaults
# And 'Approved' loans with very low credit scores might be at risk

df['is_default'] = 0
df.loc[(df['loan_status'] == 'Closed') & (df['credit_score'] < 600), 'is_default'] = 1

# Also consider high debt-to-income ratio as potential default indicator
high_dti_threshold = df['debt_to_income_ratio'].quantile(0.9)
df.loc[(df['debt_to_income_ratio'] > high_dti_threshold) & 
       (df['loan_status'] == 'Closed'), 'is_default'] = 1

# Calculate default rate
total_loans = len(df[df['loan_status'].isin(['Approved', 'Closed'])])
defaulted_loans = df['is_default'].sum()
default_rate = (defaulted_loans / total_loans * 100) if total_loans > 0 else 0

print(f"\nDefault Rate Calculation:")
print(f"Total loans (Approved + Closed): {total_loans}")
print(f"Number of defaults: {defaulted_loans}")
print(f"Default Rate: {default_rate:.2f}%")

# Alternative: Calculate default rate by loan status
print(f"\nDefault Rate by Loan Status:")
for status in df['loan_status'].unique():
    status_df = df[df['loan_status'] == status]
    defaults_in_status = status_df['is_default'].sum()
    print(f"  {status}: {defaults_in_status}/{len(status_df)} ({defaults_in_status/len(status_df)*100:.2f}%)")

# ============================================================================
# 5. CUSTOMER RISK SEGMENTATION
# ============================================================================

print("\n" + "=" * 80)
print("STEP 5: CUSTOMER RISK SEGMENTATION")
print("=" * 80)

# Create risk score based on multiple factors
def calculate_risk_score(row):
    """
    Calculate risk score based on:
    - Credit score (lower = higher risk)
    - Debt-to-income ratio (higher = higher risk)
    - Account balance (lower = higher risk)
    - Age (very young or very old = higher risk)
    """
    risk_score = 0
    
    # Credit score component (0-40 points)
    if row['credit_score'] >= 750:
        risk_score += 0
    elif row['credit_score'] >= 700:
        risk_score += 10
    elif row['credit_score'] >= 650:
        risk_score += 20
    elif row['credit_score'] >= 600:
        risk_score += 30
    else:
        risk_score += 40
    
    # Debt-to-income ratio component (0-30 points)
    if row['debt_to_income_ratio'] < 0.3:
        risk_score += 0
    elif row['debt_to_income_ratio'] < 0.5:
        risk_score += 10
    elif row['debt_to_income_ratio'] < 0.7:
        risk_score += 20
    else:
        risk_score += 30
    
    # Account balance component (0-20 points)
    if row['account_balance'] > row['loan_amount']:
        risk_score += 0
    elif row['account_balance'] > row['loan_amount'] * 0.5:
        risk_score += 10
    else:
        risk_score += 20
    
    # Age component (0-10 points)
    if 30 <= row['age'] <= 60:
        risk_score += 0
    elif 25 <= row['age'] < 30 or 60 < row['age'] <= 70:
        risk_score += 5
    else:
        risk_score += 10
    
    return risk_score

# Calculate risk score for each customer
df['risk_score'] = df.apply(calculate_risk_score, axis=1)

# Segment customers into risk groups
def assign_risk_group(risk_score):
    if risk_score <= 20:
        return 'Low Risk'
    elif risk_score <= 40:
        return 'Medium Risk'
    elif risk_score <= 60:
        return 'High Risk'
    else:
        return 'Very High Risk'

df['risk_group'] = df['risk_score'].apply(assign_risk_group)

# Display risk segmentation results
print("\nRisk Group Distribution:")
risk_distribution = df['risk_group'].value_counts()
print(risk_distribution)
print(f"\nRisk Group Percentages:")
print(df['risk_group'].value_counts(normalize=True) * 100)

# Detailed analysis by risk group
print("\nDetailed Analysis by Risk Group:")
for risk_group in ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']:
    risk_df = df[df['risk_group'] == risk_group]
    if len(risk_df) > 0:
        print(f"\n{risk_group} ({len(risk_df)} customers):")
        print(f"  Average Credit Score: {risk_df['credit_score'].mean():.2f}")
        print(f"  Average Income: {risk_df['income'].mean():.2f}")
        print(f"  Average Loan Amount: {risk_df['loan_amount'].mean():.2f}")
        print(f"  Average Debt-to-Income Ratio: {risk_df['debt_to_income_ratio'].mean():.3f}")
        print(f"  Default Rate: {(risk_df['is_default'].sum() / len(risk_df) * 100):.2f}%")
        print(f"  Average Risk Score: {risk_df['risk_score'].mean():.2f}")

# Visualize risk segmentation
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Customer Risk Segmentation Analysis', fontsize=16, fontweight='bold')

# 1. Risk Group Distribution
risk_counts = df['risk_group'].value_counts()
colors = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
axes[0, 0].bar(risk_counts.index, risk_counts.values, color=colors)
axes[0, 0].set_title('Risk Group Distribution', fontweight='bold')
axes[0, 0].set_xlabel('Risk Group')
axes[0, 0].set_ylabel('Number of Customers')
axes[0, 0].tick_params(axis='x', rotation=45)

# 2. Credit Score by Risk Group
risk_groups = ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
box_data_credit = [df[df['risk_group'] == group]['credit_score'].values for group in risk_groups]
axes[0, 1].boxplot(box_data_credit, labels=risk_groups)
axes[0, 1].set_title('Credit Score by Risk Group', fontweight='bold')
axes[0, 1].set_xlabel('Risk Group')
axes[0, 1].set_ylabel('Credit Score')
axes[0, 1].tick_params(axis='x', rotation=45)

# 3. Debt-to-Income Ratio by Risk Group
box_data_dti = [df[df['risk_group'] == group]['debt_to_income_ratio'].values for group in risk_groups]
axes[1, 0].boxplot(box_data_dti, labels=risk_groups)
axes[1, 0].set_title('Debt-to-Income Ratio by Risk Group', fontweight='bold')
axes[1, 0].set_xlabel('Risk Group')
axes[1, 0].set_ylabel('Debt-to-Income Ratio')
axes[1, 0].tick_params(axis='x', rotation=45)

# 4. Default Rate by Risk Group
default_rates = []
for group in risk_groups:
    group_df = df[df['risk_group'] == group]
    if len(group_df) > 0:
        default_rate_group = (group_df['is_default'].sum() / len(group_df)) * 100
        default_rates.append(default_rate_group)
    else:
        default_rates.append(0)

axes[1, 1].bar(risk_groups, default_rates, color=colors)
axes[1, 1].set_title('Default Rate by Risk Group', fontweight='bold')
axes[1, 1].set_xlabel('Risk Group')
axes[1, 1].set_ylabel('Default Rate (%)')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('risk_segmentation.png', dpi=300, bbox_inches='tight')
print("\nRisk segmentation visualizations saved to 'risk_segmentation.png'")

# ============================================================================
# SUMMARY AND EXPORT
# ============================================================================

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)

print(f"\nDataset Shape: {df.shape}")
print(f"Default Rate: {default_rate:.2f}%")
print(f"\nRisk Group Distribution:")
for group, count in risk_distribution.items():
    print(f"  {group}: {count} ({count/len(df)*100:.2f}%)")

# Export cleaned and enriched dataset
output_file = 'banking_data_analyzed.csv'
df.to_csv(output_file, index=False)
print(f"\nAnalyzed dataset exported to '{output_file}'")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)
