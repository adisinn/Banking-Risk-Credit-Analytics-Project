"""
Rule-Based Customer Risk Segmentation for Banking Dataset
This script implements a rule-based risk segmentation system using:
- credit_score
- income
- loan_amount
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
# LOAD DATA
# ============================================================================

print("=" * 80)
print("RULE-BASED CUSTOMER RISK SEGMENTATION")
print("=" * 80)

df = pd.read_csv('dataset/synthetic_banking_data.csv')
print(f"\nDataset loaded: {df.shape[0]} customers, {df.shape[1]} features")

# ============================================================================
# CALCULATE RISK SCORE USING credit_score, income, loan_amount
# ============================================================================

print("\n" + "=" * 80)
print("STEP 1: CALCULATING CUSTOMER RISK SCORE")
print("=" * 80)

def calculate_risk_score(credit_score, income, loan_amount):
    """
    Calculate risk score (0-100) based on:
    - credit_score: Higher is better (300-850 range)
    - income: Higher is better
    - loan_amount: Lower relative to income is better
    
    Returns: Risk score from 0 (lowest risk) to 100 (highest risk)
    """
    risk_score = 0
    
    # 1. Credit Score Component (0-50 points)
    # Lower credit score = higher risk
    if credit_score >= 750:
        credit_risk = 0  # Excellent
    elif credit_score >= 700:
        credit_risk = 10  # Good
    elif credit_score >= 650:
        credit_risk = 20  # Fair
    elif credit_score >= 600:
        credit_risk = 30  # Poor
    else:
        credit_risk = 50  # Very Poor
    
    # 2. Debt-to-Income Ratio Component (0-30 points)
    # Calculate loan-to-income ratio
    if income > 0:
        loan_to_income_ratio = loan_amount / income
    else:
        loan_to_income_ratio = float('inf')  # Infinite risk if no income
    
    if loan_to_income_ratio < 0.3:
        dti_risk = 0  # Very low debt burden
    elif loan_to_income_ratio < 0.5:
        dti_risk = 8  # Low debt burden
    elif loan_to_income_ratio < 0.7:
        dti_risk = 15  # Moderate debt burden
    elif loan_to_income_ratio < 1.0:
        dti_risk = 25  # High debt burden
    else:
        dti_risk = 30  # Very high debt burden
    
    # 3. Income Level Component (0-20 points)
    # Lower income = higher risk (relative to loan amount)
    # Calculate income adequacy
    if income > 0:
        income_adequacy = income / (loan_amount + 1)  # How much income relative to loan
    else:
        income_adequacy = 0
    
    if income_adequacy >= 2.0:
        income_risk = 0  # Income is 2x+ the loan amount
    elif income_adequacy >= 1.5:
        income_risk = 5  # Income is 1.5-2x the loan amount
    elif income_adequacy >= 1.0:
        income_risk = 10  # Income is 1-1.5x the loan amount
    elif income_adequacy >= 0.7:
        income_risk = 15  # Income is 0.7-1x the loan amount
    else:
        income_risk = 20  # Income is less than 0.7x the loan amount
    
    # Total risk score (0-100)
    risk_score = credit_risk + dti_risk + income_risk
    
    return min(risk_score, 100)  # Cap at 100

# Apply risk score calculation
df['risk_score'] = df.apply(
    lambda row: calculate_risk_score(
        row['credit_score'], 
        row['income'], 
        row['loan_amount']
    ), 
    axis=1
)

# Also store loan_to_income_ratio for analysis
df['loan_to_income_ratio'] = df['loan_amount'] / (df['income'] + 1)

print("\nRisk Score Statistics:")
print(df['risk_score'].describe())
print(f"\nRisk Score Distribution:")
print(pd.cut(df['risk_score'], bins=[0, 25, 50, 75, 100], 
             labels=['0-25', '26-50', '51-75', '76-100']).value_counts().sort_index())

# ============================================================================
# RULE-BASED RISK SEGMENTATION
# ============================================================================

print("\n" + "=" * 80)
print("STEP 2: RULE-BASED RISK SEGMENTATION")
print("=" * 80)

def assign_risk_segment(credit_score, income, loan_amount):
    """
    Rule-based risk segmentation using explicit rules on:
    - credit_score
    - income
    - loan_amount
    
    Returns: Risk segment (Low Risk, Medium Risk, High Risk, Very High Risk)
    """
    # Calculate loan-to-income ratio
    loan_to_income = loan_amount / (income + 1)
    
    # RULE 1: LOW RISK
    # Conditions: High credit score AND low debt burden AND adequate income
    if (credit_score >= 700 and 
        loan_to_income < 0.5 and 
        income >= loan_amount * 1.5):
        return 'Low Risk'
    
    # RULE 2: VERY HIGH RISK
    # Conditions: Low credit score OR very high debt burden OR insufficient income
    if (credit_score < 600 or 
        loan_to_income >= 1.0 or 
        income < loan_amount * 0.7):
        return 'Very High Risk'
    
    # RULE 3: HIGH RISK
    # Conditions: Poor credit score OR high debt burden
    if (credit_score < 650 or 
        loan_to_income >= 0.7):
        return 'High Risk'
    
    # RULE 4: MEDIUM RISK
    # All other cases
    return 'Medium Risk'

# Apply rule-based segmentation
df['risk_segment'] = df.apply(
    lambda row: assign_risk_segment(
        row['credit_score'],
        row['income'],
        row['loan_amount']
    ),
    axis=1
)

# Display segmentation rules
print("\n" + "-" * 80)
print("SEGMENTATION RULES:")
print("-" * 80)
print("""
LOW RISK:
  - Credit Score >= 700
  - Loan-to-Income Ratio < 0.5
  - Income >= 1.5 × Loan Amount

VERY HIGH RISK:
  - Credit Score < 600 OR
  - Loan-to-Income Ratio >= 1.0 OR
  - Income < 0.7 × Loan Amount

HIGH RISK:
  - Credit Score < 650 OR
  - Loan-to-Income Ratio >= 0.7

MEDIUM RISK:
  - All other cases
""")

# Display results
print("\n" + "-" * 80)
print("RISK SEGMENTATION RESULTS:")
print("-" * 80)

risk_distribution = df['risk_segment'].value_counts()
print("\nRisk Segment Distribution:")
for segment in ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']:
    count = risk_distribution.get(segment, 0)
    percentage = (count / len(df)) * 100
    print(f"  {segment:20s}: {count:5d} customers ({percentage:5.2f}%)")

# ============================================================================
# DETAILED ANALYSIS BY RISK SEGMENT
# ============================================================================

print("\n" + "=" * 80)
print("STEP 3: DETAILED ANALYSIS BY RISK SEGMENT")
print("=" * 80)

# Create summary statistics for each risk segment
summary_stats = []

for segment in ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']:
    segment_df = df[df['risk_segment'] == segment]
    
    if len(segment_df) > 0:
        stats = {
            'Segment': segment,
            'Count': len(segment_df),
            'Avg Credit Score': segment_df['credit_score'].mean(),
            'Min Credit Score': segment_df['credit_score'].min(),
            'Max Credit Score': segment_df['credit_score'].max(),
            'Avg Income': segment_df['income'].mean(),
            'Avg Loan Amount': segment_df['loan_amount'].mean(),
            'Avg Loan-to-Income Ratio': segment_df['loan_to_income_ratio'].mean(),
            'Avg Risk Score': segment_df['risk_score'].mean(),
        }
        summary_stats.append(stats)
        
        print(f"\n{segment} ({len(segment_df)} customers):")
        print(f"  Average Credit Score: {stats['Avg Credit Score']:.2f}")
        print(f"  Credit Score Range: {stats['Min Credit Score']:.0f} - {stats['Max Credit Score']:.0f}")
        print(f"  Average Income: ${stats['Avg Income']:,.2f}")
        print(f"  Average Loan Amount: ${stats['Avg Loan Amount']:,.2f}")
        print(f"  Average Loan-to-Income Ratio: {stats['Avg Loan-to-Income Ratio']:.3f}")
        print(f"  Average Risk Score: {stats['Avg Risk Score']:.2f}")

# Create summary DataFrame
summary_df = pd.DataFrame(summary_stats)
print("\n" + "-" * 80)
print("SUMMARY TABLE:")
print("-" * 80)
print(summary_df.to_string(index=False))

# ============================================================================
# VISUALIZATIONS
# ============================================================================

print("\n" + "=" * 80)
print("STEP 4: GENERATING VISUALIZATIONS")
print("=" * 80)

# Create comprehensive visualization
fig = plt.figure(figsize=(20, 14))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# 1. Risk Segment Distribution (Pie Chart)
ax1 = fig.add_subplot(gs[0, 0])
risk_counts = df['risk_segment'].value_counts()
colors = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
ax1.pie(risk_counts.values, labels=risk_counts.index, autopct='%1.1f%%', 
        colors=colors, startangle=90, textprops={'fontsize': 10, 'fontweight': 'bold'})
ax1.set_title('Risk Segment Distribution', fontsize=12, fontweight='bold', pad=20)

# 2. Credit Score by Risk Segment (Box Plot)
ax2 = fig.add_subplot(gs[0, 1])
segments = ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
box_data = [df[df['risk_segment'] == seg]['credit_score'].values for seg in segments]
bp = ax2.boxplot(box_data, labels=segments, patch_artist=True)
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax2.set_title('Credit Score by Risk Segment', fontsize=12, fontweight='bold')
ax2.set_ylabel('Credit Score')
ax2.tick_params(axis='x', rotation=45)

# 3. Loan-to-Income Ratio by Risk Segment (Box Plot)
ax3 = fig.add_subplot(gs[0, 2])
box_data_dti = [df[df['risk_segment'] == seg]['loan_to_income_ratio'].values for seg in segments]
bp2 = ax3.boxplot(box_data_dti, labels=segments, patch_artist=True)
for patch, color in zip(bp2['boxes'], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax3.set_title('Loan-to-Income Ratio by Risk Segment', fontsize=12, fontweight='bold')
ax3.set_ylabel('Loan-to-Income Ratio')
ax3.tick_params(axis='x', rotation=45)

# 4. Risk Score Distribution (Histogram)
ax4 = fig.add_subplot(gs[1, 0])
ax4.hist(df['risk_score'], bins=30, color='steelblue', edgecolor='black', alpha=0.7)
ax4.axvline(df['risk_score'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["risk_score"].mean():.1f}')
ax4.set_title('Risk Score Distribution', fontsize=12, fontweight='bold')
ax4.set_xlabel('Risk Score')
ax4.set_ylabel('Frequency')
ax4.legend()

# 5. Credit Score vs Loan-to-Income Ratio (Scatter by Risk Segment)
ax5 = fig.add_subplot(gs[1, 1])
for i, segment in enumerate(segments):
    segment_df = df[df['risk_segment'] == segment]
    ax5.scatter(segment_df['loan_to_income_ratio'], segment_df['credit_score'], 
               alpha=0.5, s=20, label=segment, color=colors[i])
ax5.set_title('Credit Score vs Loan-to-Income Ratio', fontsize=12, fontweight='bold')
ax5.set_xlabel('Loan-to-Income Ratio')
ax5.set_ylabel('Credit Score')
ax5.legend(fontsize=8)

# 6. Income vs Loan Amount (Scatter by Risk Segment)
ax6 = fig.add_subplot(gs[1, 2])
for i, segment in enumerate(segments):
    segment_df = df[df['risk_segment'] == segment]
    ax6.scatter(segment_df['loan_amount'], segment_df['income'], 
               alpha=0.5, s=20, label=segment, color=colors[i])
ax6.plot([0, df['loan_amount'].max()], [0, df['loan_amount'].max()], 
        'k--', linewidth=1, label='Loan = Income')
ax6.plot([0, df['loan_amount'].max()], [0, df['loan_amount'].max() * 1.5], 
        'g--', linewidth=1, label='Income = 1.5× Loan')
ax6.set_title('Income vs Loan Amount', fontsize=12, fontweight='bold')
ax6.set_xlabel('Loan Amount')
ax6.set_ylabel('Income')
ax6.legend(fontsize=8)

# 7. Average Metrics by Risk Segment (Bar Chart)
ax7 = fig.add_subplot(gs[2, :])
x = np.arange(len(segments))
width = 0.25

# Normalize values for comparison (0-1 scale)
credit_norm = [df[df['risk_segment'] == seg]['credit_score'].mean() / 850 for seg in segments]
dti_norm = [1 - min(df[df['risk_segment'] == seg]['loan_to_income_ratio'].mean() / 2, 1) for seg in segments]
risk_norm = [1 - df[df['risk_segment'] == seg]['risk_score'].mean() / 100 for seg in segments]

ax7.bar(x - width, credit_norm, width, label='Credit Score (normalized)', color=colors[0], alpha=0.7)
ax7.bar(x, dti_norm, width, label='Low DTI Ratio (normalized)', color=colors[1], alpha=0.7)
ax7.bar(x + width, risk_norm, width, label='Low Risk Score (normalized)', color=colors[2], alpha=0.7)

ax7.set_xlabel('Risk Segment', fontweight='bold')
ax7.set_ylabel('Normalized Score (0-1)', fontweight='bold')
ax7.set_title('Normalized Metrics by Risk Segment', fontsize=12, fontweight='bold')
ax7.set_xticks(x)
ax7.set_xticklabels(segments, rotation=45, ha='right')
ax7.legend()
ax7.grid(axis='y', alpha=0.3)

plt.suptitle('Rule-Based Customer Risk Segmentation Analysis', 
             fontsize=16, fontweight='bold', y=0.995)

plt.savefig('rule_based_risk_segmentation.png', dpi=300, bbox_inches='tight')
print("Visualizations saved to 'rule_based_risk_segmentation.png'")

# ============================================================================
# EXPORT RESULTS
# ============================================================================

print("\n" + "=" * 80)
print("STEP 5: EXPORTING RESULTS")
print("=" * 80)

# Export dataset with risk scores and segments
output_file = 'banking_data_with_risk_segmentation.csv'
df_export = df[['customer_id', 'age', 'income', 'credit_score', 'account_balance', 
                'loan_amount', 'loan_status', 'transaction_amount', 
                'loan_to_income_ratio', 'risk_score', 'risk_segment']]
df_export.to_csv(output_file, index=False)
print(f"\nDataset with risk segmentation exported to '{output_file}'")

# Export summary statistics
summary_file = 'risk_segmentation_summary.csv'
summary_df.to_csv(summary_file, index=False)
print(f"Summary statistics exported to '{summary_file}'")

# ============================================================================
# FINAL SUMMARY
# ============================================================================

print("\n" + "=" * 80)
print("FINAL SUMMARY")
print("=" * 80)

print(f"\nTotal Customers Analyzed: {len(df)}")
print(f"\nRisk Score Range: {df['risk_score'].min():.1f} - {df['risk_score'].max():.1f}")
print(f"Average Risk Score: {df['risk_score'].mean():.2f}")

print(f"\nRisk Segmentation Breakdown:")
for segment in ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']:
    count = risk_distribution.get(segment, 0)
    percentage = (count / len(df)) * 100
    avg_risk_score = df[df['risk_segment'] == segment]['risk_score'].mean()
    print(f"  {segment:20s}: {count:5d} ({percentage:5.2f}%) | Avg Risk Score: {avg_risk_score:.2f}")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)
