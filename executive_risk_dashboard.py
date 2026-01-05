"""
Executive Risk Dashboard for Senior Management
High-level visualizations for banking risk analysis presentation
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Rectangle
import warnings
warnings.filterwarnings('ignore')

# Set professional style for executive presentations
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (16, 10)
plt.rcParams['font.size'] = 11
plt.rcParams['axes.labelsize'] = 12
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10
plt.rcParams['legend.fontsize'] = 10
plt.rcParams['figure.titlesize'] = 16

# Load data
print("Loading data...")
df = pd.read_csv('banking_data_with_risk_segmentation.csv')

# Calculate key metrics
total_customers = len(df)
total_loan_portfolio = df['loan_amount'].sum()
avg_risk_score = df['risk_score'].mean()

# Calculate portfolio at risk
portfolio_at_risk = df[df['risk_segment'].isin(['High Risk', 'Very High Risk'])]['loan_amount'].sum()
portfolio_at_risk_pct = (portfolio_at_risk / total_loan_portfolio) * 100

# Calculate expected loss (simplified)
df['expected_loss'] = df['loan_amount'] * (df['risk_score'] / 100) * 0.1  # 10% of risk score as loss rate
total_expected_loss = df['expected_loss'].sum()

print(f"Total Customers: {total_customers:,}")
print(f"Total Loan Portfolio: ${total_loan_portfolio:,.0f}")
print(f"Portfolio at Risk: ${portfolio_at_risk:,.0f} ({portfolio_at_risk_pct:.1f}%)")
print(f"Expected Loss: ${total_expected_loss:,.0f}")

# ============================================================================
# VISUALIZATION 1: EXECUTIVE SUMMARY DASHBOARD
# ============================================================================

def create_executive_dashboard():
    """Create comprehensive executive dashboard"""
    
    fig = plt.figure(figsize=(20, 12))
    gs = fig.add_gridspec(3, 4, hspace=0.35, wspace=0.3, 
                          left=0.05, right=0.95, top=0.93, bottom=0.07)
    
    # Main title
    fig.suptitle('Banking Risk Analysis - Executive Dashboard', 
                 fontsize=20, fontweight='bold', y=0.98)
    
    # ========================================================================
    # 1. KEY METRICS CARDS (Top Row)
    # ========================================================================
    
    # Metric 1: Total Portfolio
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.axis('off')
    ax1.text(0.5, 0.7, f'${total_loan_portfolio/1e9:.2f}B', 
             ha='center', va='center', fontsize=28, fontweight='bold', color='#2c3e50')
    ax1.text(0.5, 0.4, 'Total Loan Portfolio', 
             ha='center', va='center', fontsize=14, color='#7f8c8d')
    ax1.add_patch(Rectangle((0.1, 0.1), 0.8, 0.8, fill=False, 
                           edgecolor='#3498db', linewidth=3))
    
    # Metric 2: Portfolio at Risk
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis('off')
    ax2.text(0.5, 0.7, f'{portfolio_at_risk_pct:.1f}%', 
             ha='center', va='center', fontsize=28, fontweight='bold', color='#e74c3c')
    ax2.text(0.5, 0.4, 'Portfolio at Risk', 
             ha='center', va='center', fontsize=14, color='#7f8c8d')
    ax2.text(0.5, 0.2, f'${portfolio_at_risk/1e9:.2f}B', 
             ha='center', va='center', fontsize=16, color='#e74c3c')
    ax2.add_patch(Rectangle((0.1, 0.1), 0.8, 0.8, fill=False, 
                           edgecolor='#e74c3c', linewidth=3))
    
    # Metric 3: Average Risk Score
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis('off')
    ax3.text(0.5, 0.7, f'{avg_risk_score:.1f}', 
             ha='center', va='center', fontsize=28, fontweight='bold', color='#f39c12')
    ax3.text(0.5, 0.4, 'Average Risk Score', 
             ha='center', va='center', fontsize=14, color='#7f8c8d')
    ax3.text(0.5, 0.2, f'Scale: 0-100', 
             ha='center', va='center', fontsize=12, color='#95a5a6')
    ax3.add_patch(Rectangle((0.1, 0.1), 0.8, 0.8, fill=False, 
                           edgecolor='#f39c12', linewidth=3))
    
    # Metric 4: Expected Loss
    ax4 = fig.add_subplot(gs[0, 3])
    ax4.axis('off')
    ax4.text(0.5, 0.7, f'${total_expected_loss/1e6:.1f}M', 
             ha='center', va='center', fontsize=28, fontweight='bold', color='#9b59b6')
    ax4.text(0.5, 0.4, 'Expected Loss', 
             ha='center', va='center', fontsize=14, color='#7f8c8d')
    ax4.text(0.5, 0.2, f'{(total_expected_loss/total_loan_portfolio)*100:.2f}% of portfolio', 
             ha='center', va='center', fontsize=12, color='#95a5a6')
    ax4.add_patch(Rectangle((0.1, 0.1), 0.8, 0.8, fill=False, 
                           edgecolor='#9b59b6', linewidth=3))
    
    # ========================================================================
    # 2. RISK DISTRIBUTION (Pie Chart)
    # ========================================================================
    
    ax5 = fig.add_subplot(gs[1, 0])
    risk_counts = df['risk_segment'].value_counts()
    colors_risk = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
    order = ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
    risk_counts_ordered = [risk_counts.get(seg, 0) for seg in order]
    
    wedges, texts, autotexts = ax5.pie(risk_counts_ordered, labels=order, 
                                       autopct='%1.1f%%', colors=colors_risk,
                                       startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
    ax5.set_title('Customer Risk Distribution', fontsize=14, fontweight='bold', pad=15)
    
    # ========================================================================
    # 3. PORTFOLIO VALUE BY RISK SEGMENT (Stacked Bar)
    # ========================================================================
    
    ax6 = fig.add_subplot(gs[1, 1])
    portfolio_by_risk = df.groupby('risk_segment')['loan_amount'].sum().sort_values(ascending=False)
    portfolio_by_risk_ordered = [portfolio_by_risk.get(seg, 0) for seg in order]
    
    bars = ax6.bar(order, portfolio_by_risk_ordered, color=colors_risk, alpha=0.8, edgecolor='black', linewidth=1.5)
    ax6.set_title('Portfolio Value by Risk Segment', fontsize=14, fontweight='bold', pad=15)
    ax6.set_ylabel('Loan Amount ($)', fontweight='bold')
    ax6.set_xticklabels(order, rotation=45, ha='right')
    ax6.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e9:.1f}B'))
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax6.text(bar.get_x() + bar.get_width()/2., height,
                f'${height/1e9:.2f}B',
                ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    # ========================================================================
    # 4. RISK SCORE DISTRIBUTION (Histogram with KDE)
    # ========================================================================
    
    ax7 = fig.add_subplot(gs[1, 2])
    ax7.hist(df['risk_score'], bins=30, color='steelblue', alpha=0.7, edgecolor='black', density=True)
    ax7.axvline(avg_risk_score, color='red', linestyle='--', linewidth=2.5, 
               label=f'Mean: {avg_risk_score:.1f}')
    ax7.axvline(50, color='orange', linestyle='--', linewidth=2, alpha=0.7, label='Medium Risk Threshold')
    ax7.set_title('Risk Score Distribution', fontsize=14, fontweight='bold', pad=15)
    ax7.set_xlabel('Risk Score', fontweight='bold')
    ax7.set_ylabel('Density', fontweight='bold')
    ax7.legend()
    ax7.grid(True, alpha=0.3)
    
    # ========================================================================
    # 5. CREDIT SCORE vs LOAN AMOUNT (Bubble Chart by Risk)
    # ========================================================================
    
    ax8 = fig.add_subplot(gs[1, 3])
    for i, segment in enumerate(order):
        segment_df = df[df['risk_segment'] == segment]
        if len(segment_df) > 0:
            # Sample for visualization if too many points
            if len(segment_df) > 500:
                segment_df = segment_df.sample(500)
            ax8.scatter(segment_df['loan_amount'], segment_df['credit_score'], 
                       s=segment_df['risk_score']*2, alpha=0.5, 
                       label=segment, color=colors_risk[i], edgecolors='black', linewidth=0.5)
    
    ax8.set_title('Credit Score vs Loan Amount\n(Bubble size = Risk Score)', 
                  fontsize=14, fontweight='bold', pad=15)
    ax8.set_xlabel('Loan Amount ($)', fontweight='bold')
    ax8.set_ylabel('Credit Score', fontweight='bold')
    ax8.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.0f}M'))
    ax8.legend(fontsize=9, loc='upper right')
    ax8.grid(True, alpha=0.3)
    
    # ========================================================================
    # 6. RISK CONCENTRATION HEATMAP
    # ========================================================================
    
    ax9 = fig.add_subplot(gs[2, 0:2])
    
    # Create bins for credit score and loan-to-income ratio
    df['credit_bin'] = pd.cut(df['credit_score'], bins=[0, 600, 650, 700, 750, 850], 
                              labels=['<600', '600-649', '650-699', '700-749', '750+'])
    df['dti_bin'] = pd.cut(df['loan_to_income_ratio'], 
                          bins=[0, 0.5, 0.7, 1.0, 2.0, 10], 
                          labels=['<0.5', '0.5-0.7', '0.7-1.0', '1.0-2.0', '2.0+'])
    
    # Create heatmap data
    heatmap_data = df.groupby(['credit_bin', 'dti_bin'])['loan_amount'].sum().unstack(fill_value=0)
    heatmap_data_pct = heatmap_data / heatmap_data.sum().sum() * 100
    
    sns.heatmap(heatmap_data_pct, annot=True, fmt='.1f', cmap='YlOrRd', 
                ax=ax9, cbar_kws={'label': 'Portfolio %'}, 
                linewidths=1, linecolor='black', annot_kws={'fontsize': 10, 'fontweight': 'bold'})
    ax9.set_title('Risk Concentration Heatmap\n(% of Total Portfolio)', 
                  fontsize=14, fontweight='bold', pad=15)
    ax9.set_xlabel('Loan-to-Income Ratio', fontweight='bold')
    ax9.set_ylabel('Credit Score Range', fontweight='bold')
    
    # ========================================================================
    # 7. EXPECTED LOSS BY RISK SEGMENT
    # ========================================================================
    
    ax10 = fig.add_subplot(gs[2, 2])
    loss_by_risk = df.groupby('risk_segment')['expected_loss'].sum()
    loss_by_risk_ordered = [loss_by_risk.get(seg, 0) for seg in order]
    
    bars = ax10.barh(order, loss_by_risk_ordered, color=colors_risk, alpha=0.8, 
                     edgecolor='black', linewidth=1.5)
    ax10.set_title('Expected Loss by Risk Segment', fontsize=14, fontweight='bold', pad=15)
    ax10.set_xlabel('Expected Loss ($)', fontweight='bold')
    ax10.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.0f}M'))
    
    # Add value labels
    for i, bar in enumerate(bars):
        width = bar.get_width()
        ax10.text(width, bar.get_y() + bar.get_height()/2.,
                 f'${width/1e6:.1f}M',
                 ha='left', va='center', fontsize=10, fontweight='bold')
    
    # ========================================================================
    # 8. RISK TREND BY AGE GROUP
    # ========================================================================
    
    ax11 = fig.add_subplot(gs[2, 3])
    df['age_group'] = pd.cut(df['age'], bins=[0, 30, 40, 50, 60, 100], 
                             labels=['18-30', '31-40', '41-50', '51-60', '60+'])
    
    age_risk = df.groupby('age_group')['risk_score'].mean()
    
    bars = ax11.bar(age_risk.index, age_risk.values, color='coral', alpha=0.8, 
                   edgecolor='black', linewidth=1.5)
    ax11.set_title('Average Risk Score by Age Group', fontsize=14, fontweight='bold', pad=15)
    ax11.set_xlabel('Age Group', fontweight='bold')
    ax11.set_ylabel('Average Risk Score', fontweight='bold')
    ax11.set_ylim([0, 100])
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax11.text(bar.get_x() + bar.get_width()/2., height,
                 f'{height:.1f}',
                 ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.savefig('executive_risk_dashboard.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("\nExecutive dashboard saved to 'executive_risk_dashboard.png'")
    plt.close()

# ============================================================================
# VISUALIZATION 2: RISK CONCENTRATION DASHBOARD
# ============================================================================

def create_risk_concentration_dashboard():
    """Create risk concentration analysis dashboard"""
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Risk Concentration Analysis', fontsize=18, fontweight='bold', y=0.98)
    
    # 1. Portfolio Distribution by Risk (Donut Chart)
    ax1 = axes[0, 0]
    portfolio_by_risk = df.groupby('risk_segment')['loan_amount'].sum()
    order = ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
    portfolio_ordered = [portfolio_by_risk.get(seg, 0) for seg in order]
    colors_risk = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
    
    wedges, texts, autotexts = ax1.pie(portfolio_ordered, labels=order, autopct='%1.1f%%',
                                       colors=colors_risk, startangle=90,
                                       pctdistance=0.85, textprops={'fontsize': 11, 'fontweight': 'bold'})
    
    # Draw circle for donut
    centre_circle = plt.Circle((0,0), 0.70, fc='white')
    ax1.add_artist(centre_circle)
    
    # Add total in center
    ax1.text(0, 0, f'${total_loan_portfolio/1e9:.2f}B\nTotal Portfolio', 
             ha='center', va='center', fontsize=14, fontweight='bold')
    
    ax1.set_title('Portfolio Distribution by Risk Segment', fontsize=14, fontweight='bold', pad=20)
    
    # 2. Top 10% Risk Customers Impact
    ax2 = axes[0, 1]
    df_sorted = df.sort_values('risk_score', ascending=False)
    top_10_pct = int(len(df) * 0.1)
    top_risk_customers = df_sorted.head(top_10_pct)
    
    cumulative_loan = top_risk_customers['loan_amount'].cumsum()
    cumulative_pct = (cumulative_loan / total_loan_portfolio) * 100
    
    ax2.plot(range(len(cumulative_pct)), cumulative_pct, linewidth=3, color='#e74c3c')
    ax2.fill_between(range(len(cumulative_pct)), cumulative_pct, alpha=0.3, color='#e74c3c')
    ax2.axhline(10, color='orange', linestyle='--', linewidth=2, label='10% of customers')
    ax2.set_title(f'Top 10% Highest Risk Customers\n({top_10_pct} customers)', 
                  fontsize=14, fontweight='bold', pad=15)
    ax2.set_xlabel('Customer Rank (by Risk Score)', fontweight='bold')
    ax2.set_ylabel('% of Total Portfolio', fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # 3. Risk Score vs Loan Amount (Color by Risk Segment)
    ax3 = axes[1, 0]
    for i, segment in enumerate(order):
        segment_df = df[df['risk_segment'] == segment]
        if len(segment_df) > 1000:
            segment_df = segment_df.sample(1000)
        ax3.scatter(segment_df['loan_amount'], segment_df['risk_score'], 
                   alpha=0.4, s=30, label=segment, color=colors_risk[i])
    
    ax3.set_title('Risk Score vs Loan Amount', fontsize=14, fontweight='bold', pad=15)
    ax3.set_xlabel('Loan Amount ($)', fontweight='bold')
    ax3.set_ylabel('Risk Score', fontweight='bold')
    ax3.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.0f}M'))
    ax3.legend(fontsize=9)
    ax3.grid(True, alpha=0.3)
    
    # 4. Risk Segment Comparison (Multiple Metrics)
    ax4 = axes[1, 1]
    risk_metrics = df.groupby('risk_segment').agg({
        'loan_amount': 'sum',
        'credit_score': 'mean',
        'risk_score': 'mean',
        'customer_id': 'count'
    })
    
    x = np.arange(len(order))
    width = 0.2
    
    # Normalize metrics for comparison
    loan_norm = risk_metrics.loc[order, 'loan_amount'] / risk_metrics['loan_amount'].max()
    credit_norm = risk_metrics.loc[order, 'credit_score'] / 850
    risk_norm = risk_metrics.loc[order, 'risk_score'] / 100
    count_norm = risk_metrics.loc[order, 'customer_id'] / risk_metrics['customer_id'].max()
    
    ax4.bar(x - 1.5*width, loan_norm, width, label='Portfolio Value', color='#3498db', alpha=0.8)
    ax4.bar(x - 0.5*width, credit_norm, width, label='Credit Score', color='#2ecc71', alpha=0.8)
    ax4.bar(x + 0.5*width, risk_norm, width, label='Risk Score', color='#e74c3c', alpha=0.8)
    ax4.bar(x + 1.5*width, count_norm, width, label='Customer Count', color='#f39c12', alpha=0.8)
    
    ax4.set_title('Risk Segment Comparison\n(Normalized Metrics)', fontsize=14, fontweight='bold', pad=15)
    ax4.set_xlabel('Risk Segment', fontweight='bold')
    ax4.set_ylabel('Normalized Value (0-1)', fontweight='bold')
    ax4.set_xticks(x)
    ax4.set_xticklabels(order, rotation=45, ha='right')
    ax4.legend(fontsize=9)
    ax4.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('risk_concentration_dashboard.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Risk concentration dashboard saved to 'risk_concentration_dashboard.png'")
    plt.close()

# ============================================================================
# VISUALIZATION 3: ACTIONABLE INSIGHTS DASHBOARD
# ============================================================================

def create_actionable_insights_dashboard():
    """Create dashboard with actionable insights for management"""
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Actionable Risk Insights', fontsize=18, fontweight='bold', y=0.98)
    
    # 1. Customers Requiring Immediate Attention
    ax1 = axes[0, 0]
    immediate_attention = df[df['risk_segment'] == 'Very High Risk'].sort_values('risk_score', ascending=False).head(20)
    
    ax1.barh(range(len(immediate_attention)), immediate_attention['loan_amount'], 
            color='#e74c3c', alpha=0.8, edgecolor='black')
    ax1.set_yticks(range(len(immediate_attention)))
    ax1.set_yticklabels([f"Customer {idx}" for idx in immediate_attention['customer_id'].head(20)], fontsize=8)
    ax1.set_title('Top 20 Customers Requiring Immediate Attention\n(Very High Risk)', 
                  fontsize=14, fontweight='bold', pad=15)
    ax1.set_xlabel('Loan Amount ($)', fontweight='bold')
    ax1.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))
    ax1.grid(True, alpha=0.3, axis='x')
    
    # 2. Risk Mitigation Opportunities
    ax2 = axes[0, 1]
    
    # Customers who could move from High to Medium with credit improvement
    high_risk_customers = df[df['risk_segment'] == 'High Risk']
    potential_improvement = high_risk_customers[
        (high_risk_customers['credit_score'] >= 640) & 
        (high_risk_customers['credit_score'] < 650)
    ]
    
    categories = ['Immediate\nAttention', 'Credit Score\nImprovement\nOpportunity', 
                  'Debt Restructure\nCandidates', 'Income Verification\nNeeded']
    values = [
        len(df[df['risk_segment'] == 'Very High Risk']),
        len(potential_improvement),
        len(df[(df['loan_to_income_ratio'] > 1.0) & (df['risk_segment'] != 'Very High Risk')]),
        len(df[(df['income'] < df['loan_amount'] * 0.7) & (df['risk_segment'] != 'Very High Risk')])
    ]
    
    bars = ax2.bar(categories, values, color=['#e74c3c', '#f39c12', '#3498db', '#9b59b6'], 
                  alpha=0.8, edgecolor='black', linewidth=1.5)
    ax2.set_title('Risk Mitigation Opportunities', fontsize=14, fontweight='bold', pad=15)
    ax2.set_ylabel('Number of Customers', fontweight='bold')
    ax2.set_xticklabels(categories, rotation=15, ha='right')
    
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    # 3. Portfolio Risk Breakdown
    ax3 = axes[1, 0]
    
    risk_breakdown = {
        'Low Risk': df[df['risk_segment'] == 'Low Risk']['loan_amount'].sum(),
        'Medium Risk': df[df['risk_segment'] == 'Medium Risk']['loan_amount'].sum(),
        'High Risk': df[df['risk_segment'] == 'High Risk']['loan_amount'].sum(),
        'Very High Risk': df[df['risk_segment'] == 'Very High Risk']['loan_amount'].sum()
    }
    
    colors_risk = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
    wedges, texts, autotexts = ax3.pie(risk_breakdown.values(), labels=risk_breakdown.keys(),
                                       autopct=lambda pct: f'${sum(risk_breakdown.values())*pct/100/1e9:.2f}B\n({pct:.1f}%)',
                                       colors=colors_risk, startangle=90,
                                       textprops={'fontsize': 10, 'fontweight': 'bold'})
    ax3.set_title('Portfolio Risk Breakdown\n(by Loan Amount)', fontsize=14, fontweight='bold', pad=20)
    
    # 4. Risk Score Distribution by Loan Status
    ax4 = axes[1, 1]
    
    loan_statuses = df['loan_status'].unique()
    box_data = [df[df['loan_status'] == status]['risk_score'].values for status in loan_statuses]
    
    bp = ax4.boxplot(box_data, labels=loan_statuses, patch_artist=True)
    colors_status = ['#2ecc71', '#e74c3c', '#f39c12']
    for patch, color in zip(bp['boxes'], colors_status[:len(loan_statuses)]):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    
    ax4.set_title('Risk Score Distribution by Loan Status', fontsize=14, fontweight='bold', pad=15)
    ax4.set_ylabel('Risk Score', fontweight='bold')
    ax4.set_xlabel('Loan Status', fontweight='bold')
    ax4.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('actionable_insights_dashboard.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Actionable insights dashboard saved to 'actionable_insights_dashboard.png'")
    plt.close()

# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*80)
    print("CREATING EXECUTIVE DASHBOARDS")
    print("="*80)
    
    print("\n1. Creating Executive Summary Dashboard...")
    create_executive_dashboard()
    
    print("\n2. Creating Risk Concentration Dashboard...")
    create_risk_concentration_dashboard()
    
    print("\n3. Creating Actionable Insights Dashboard...")
    create_actionable_insights_dashboard()
    
    print("\n" + "="*80)
    print("ALL DASHBOARDS CREATED SUCCESSFULLY!")
    print("="*80)
    print("\nGenerated Files:")
    print("  - executive_risk_dashboard.png")
    print("  - risk_concentration_dashboard.png")
    print("  - actionable_insights_dashboard.png")
