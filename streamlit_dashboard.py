"""
Streamlit Dashboard for Banking Risk Analysis
Interactive web interface to display visualizations and work process
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Banking Risk Analysis Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2c3e50;
        text-align: center;
        padding: 1rem 0;
        border-bottom: 3px solid #3498db;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #3498db;
        margin: 0.5rem 0;
    }
    .process-step {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid #2ecc71;
    }
    .stProgress > div > div > div > div {
        background-color: #3498db;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False
if 'df' not in st.session_state:
    st.session_state.df = None

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

@st.cache_data
def load_data():
    """Load banking data"""
    try:
        df = pd.read_csv('banking_data_with_risk_segmentation.csv')
        # Ensure expected_loss column exists
        if 'expected_loss' not in df.columns:
            if 'risk_score' in df.columns:
                df['expected_loss'] = df['loan_amount'] * (df['risk_score'] / 100) * 0.1
            else:
                df['expected_loss'] = 0
        return df
    except FileNotFoundError:
        # If file doesn't exist, try to create it from rule-based segmentation
        try:
            df = pd.read_csv('dataset/synthetic_banking_data.csv')
            # Run risk segmentation
            from rule_based_risk_segmentation import calculate_risk_score, assign_risk_segment
            df['loan_to_income_ratio'] = df['loan_amount'] / (df['income'] + 1)
            df['risk_score'] = df.apply(lambda row: calculate_risk_score(
                row['credit_score'], row['income'], row['loan_amount']), axis=1)
            df['risk_segment'] = df.apply(lambda row: assign_risk_segment(
                row['credit_score'], row['income'], row['loan_amount']), axis=1)
            df['expected_loss'] = df['loan_amount'] * (df['risk_score'] / 100) * 0.1
            return df
        except:
            st.error("Could not load data. Please ensure the dataset file exists.")
            return None

def ensure_expected_loss(df):
    """Ensure expected_loss column exists"""
    if 'expected_loss' not in df.columns:
        if 'risk_score' in df.columns and 'loan_amount' in df.columns:
            df['expected_loss'] = df['loan_amount'] * (df['risk_score'] / 100) * 0.1
        else:
            df['expected_loss'] = 0
    return df

def calculate_metrics(df):
    """Calculate key metrics"""
    # Ensure expected_loss exists
    df = ensure_expected_loss(df.copy())
    
    total_customers = len(df)
    total_loan_portfolio = df['loan_amount'].sum()
    avg_risk_score = df['risk_score'].mean()
    portfolio_at_risk = df[df['risk_segment'].isin(['High Risk', 'Very High Risk'])]['loan_amount'].sum()
    portfolio_at_risk_pct = (portfolio_at_risk / total_loan_portfolio) * 100
    total_expected_loss = df['expected_loss'].sum()
    
    return {
        'total_customers': total_customers,
        'total_loan_portfolio': total_loan_portfolio,
        'avg_risk_score': avg_risk_score,
        'portfolio_at_risk': portfolio_at_risk,
        'portfolio_at_risk_pct': portfolio_at_risk_pct,
        'total_expected_loss': total_expected_loss
    }

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.title("📊 Navigation")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Select Page",
    ["🏠 Home", "📈 Executive Dashboard", "🎯 Risk Analysis", "📋 Work Process", "🔍 Data Explorer"]
)

# ============================================================================
# HOME PAGE
# ============================================================================

if page == "🏠 Home":
    st.markdown('<div class="main-header">🏦 Banking Risk Analysis Dashboard</div>', unsafe_allow_html=True)
    
    # Removed external image to prevent loading issues
    # col1, col2, col3 = st.columns([1, 2, 1])
    # with col2:
    #     st.image("https://via.placeholder.com/800x200/3498db/ffffff?text=Banking+Risk+Analysis", use_container_width=True)
    
    st.markdown("""
    ## Welcome to the Banking Risk Analysis Dashboard
    
    This interactive dashboard provides comprehensive risk analysis for banking portfolios, 
    including customer risk segmentation, portfolio analysis, and actionable insights.
    
    ### 🎯 Key Features:
    - **Executive Dashboard**: High-level KPIs and risk overview
    - **Risk Analysis**: Detailed risk segmentation and concentration analysis
    - **Work Process**: Step-by-step analysis workflow
    - **Data Explorer**: Interactive data exploration tools
    
    ### 📊 Dashboard Sections:
    1. **Executive Dashboard**: Overview of key metrics and risk distribution
    2. **Risk Analysis**: Deep dive into risk segments and patterns
    3. **Work Process**: Complete analysis workflow documentation
    4. **Data Explorer**: Interactive data filtering and exploration
    
    ---
    """)
    
    # Load data button
    if st.button("🔄 Load Data", type="primary", use_container_width=True):
        with st.spinner("Loading data..."):
            df = load_data()
            if df is not None:
                st.session_state.df = df
                st.session_state.data_loaded = True
                st.success(f"✅ Data loaded successfully! {len(df):,} customers")
                st.rerun()
    
    if st.session_state.data_loaded:
        st.info("✅ Data is loaded and ready for analysis. Navigate to other sections to explore!")

# ============================================================================
# EXECUTIVE DASHBOARD
# ============================================================================

elif page == "📈 Executive Dashboard":
    st.markdown('<div class="main-header">📈 Executive Dashboard</div>', unsafe_allow_html=True)
    
    # Load data if not loaded
    if not st.session_state.data_loaded:
        with st.spinner("Loading data..."):
            df = load_data()
            if df is not None:
                # Ensure expected_loss exists
                df = ensure_expected_loss(df)
                st.session_state.df = df
                st.session_state.data_loaded = True
            else:
                st.error("Please load data from the Home page first.")
                st.stop()
    else:
        df = st.session_state.df
        # Ensure expected_loss exists (in case it wasn't there before)
        df = ensure_expected_loss(df.copy())
        st.session_state.df = df
    
    # Calculate metrics
    metrics = calculate_metrics(df)
    
    # KPI Cards
    st.markdown("### Key Performance Indicators")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="💰 Total Loan Portfolio",
            value=f"${metrics['total_loan_portfolio']/1e9:.2f}B",
            delta=None
        )
    
    with col2:
        st.metric(
            label="⚠️ Portfolio at Risk",
            value=f"{metrics['portfolio_at_risk_pct']:.1f}%",
            delta=f"${metrics['portfolio_at_risk']/1e9:.2f}B"
        )
    
    with col3:
        st.metric(
            label="📊 Average Risk Score",
            value=f"{metrics['avg_risk_score']:.1f}",
            delta="Scale: 0-100"
        )
    
    with col4:
        st.metric(
            label="💸 Expected Loss",
            value=f"${metrics['total_expected_loss']/1e6:.1f}M",
            delta=f"{(metrics['total_expected_loss']/metrics['total_loan_portfolio']*100):.2f}%"
        )
    
    st.markdown("---")
    
    # Charts Row 1
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Risk Distribution")
        risk_counts = df['risk_segment'].value_counts()
        order = ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
        risk_counts_ordered = [risk_counts.get(seg, 0) for seg in order]
        colors = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
        
        fig_pie = px.pie(
            values=risk_counts_ordered,
            names=order,
            color_discrete_sequence=colors,
            hole=0.4
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        fig_pie.update_layout(showlegend=True, height=400)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.markdown("#### Portfolio Value by Risk Segment")
        portfolio_by_risk = df.groupby('risk_segment')['loan_amount'].sum()
        portfolio_ordered = [portfolio_by_risk.get(seg, 0) for seg in order]
        
        fig_bar = go.Figure(data=[
            go.Bar(
                x=order,
                y=portfolio_ordered,
                marker_color=colors,
                text=[f'${x/1e9:.2f}B' for x in portfolio_ordered],
                textposition='auto',
            )
        ])
        fig_bar.update_layout(
            title="Portfolio Value by Risk Segment",
            xaxis_title="Risk Segment",
            yaxis_title="Loan Amount ($)",
            height=400,
            yaxis=dict(tickformat='$,.0f')
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # Charts Row 2
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Risk Score Distribution")
        fig_hist = px.histogram(
            df,
            x='risk_score',
            nbins=30,
            title="Risk Score Distribution",
            labels={'risk_score': 'Risk Score', 'count': 'Frequency'}
        )
        fig_hist.add_vline(
            x=metrics['avg_risk_score'],
            line_dash="dash",
            line_color="red",
            annotation_text=f"Mean: {metrics['avg_risk_score']:.1f}"
        )
        fig_hist.update_layout(height=400)
        st.plotly_chart(fig_hist, use_container_width=True)
    
    with col2:
        st.markdown("#### Credit Score vs Loan Amount")
        # Sample for performance
        df_sample = df.sample(min(2000, len(df))) if len(df) > 2000 else df
        
        fig_scatter = px.scatter(
            df_sample,
            x='loan_amount',
            y='credit_score',
            size='risk_score',
            color='risk_segment',
            color_discrete_map={
                'Low Risk': '#2ecc71',
                'Medium Risk': '#f39c12',
                'High Risk': '#e67e22',
                'Very High Risk': '#e74c3c'
            },
            hover_data=['customer_id', 'income'],
            title="Credit Score vs Loan Amount (Bubble size = Risk Score)",
            labels={'loan_amount': 'Loan Amount ($)', 'credit_score': 'Credit Score'}
        )
        fig_scatter.update_layout(height=400, xaxis=dict(tickformat='$,.0f'))
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    # Risk Concentration Heatmap
    st.markdown("---")
    st.markdown("#### Risk Concentration Heatmap")
    
    df['credit_bin'] = pd.cut(df['credit_score'], bins=[0, 600, 650, 700, 750, 850], 
                              labels=['<600', '600-649', '650-699', '700-749', '750+'])
    df['dti_bin'] = pd.cut(df['loan_to_income_ratio'], 
                          bins=[0, 0.5, 0.7, 1.0, 2.0, 10], 
                          labels=['<0.5', '0.5-0.7', '0.7-1.0', '1.0-2.0', '2.0+'])
    
    heatmap_data = df.groupby(['credit_bin', 'dti_bin'])['loan_amount'].sum().unstack(fill_value=0)
    heatmap_data_pct = (heatmap_data / heatmap_data.sum().sum() * 100).round(1)
    
    fig_heatmap = px.imshow(
        heatmap_data_pct.values,
        labels=dict(x="Loan-to-Income Ratio", y="Credit Score Range", color="Portfolio %"),
        x=heatmap_data_pct.columns,
        y=heatmap_data_pct.index,
        color_continuous_scale='YlOrRd',
        text_auto='.1f',
        aspect="auto"
    )
    fig_heatmap.update_layout(height=400)
    st.plotly_chart(fig_heatmap, use_container_width=True)

# ============================================================================
# RISK ANALYSIS
# ============================================================================

elif page == "🎯 Risk Analysis":
    st.markdown('<div class="main-header">🎯 Risk Analysis</div>', unsafe_allow_html=True)
    
    if not st.session_state.data_loaded:
        st.warning("⚠️ Please load data from the Home page first.")
        st.stop()
    
    df = st.session_state.df
    
    # Filters
    st.sidebar.markdown("### 🔍 Filters")
    risk_segments = st.sidebar.multiselect(
        "Select Risk Segments",
        ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk'],
        default=['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
    )
    
    min_credit = st.sidebar.slider("Minimum Credit Score", 300, 850, 300)
    max_credit = st.sidebar.slider("Maximum Credit Score", 300, 850, 850)
    
    min_risk = st.sidebar.slider("Minimum Risk Score", 0, 100, 0)
    max_risk = st.sidebar.slider("Maximum Risk Score", 0, 100, 100)
    
    # Apply filters
    df_filtered = df[
        (df['risk_segment'].isin(risk_segments)) &
        (df['credit_score'] >= min_credit) &
        (df['credit_score'] <= max_credit) &
        (df['risk_score'] >= min_risk) &
        (df['risk_score'] <= max_risk)
    ].copy()
    
    # Ensure expected_loss column exists
    df_filtered = ensure_expected_loss(df_filtered)
    
    st.info(f"📊 Showing {len(df_filtered):,} customers (filtered from {len(df):,} total)")
    
    # Summary Statistics
    st.markdown("### Summary Statistics by Risk Segment")
    
    summary_stats = df_filtered.groupby('risk_segment').agg({
        'customer_id': 'count',
        'loan_amount': ['sum', 'mean'],
        'credit_score': 'mean',
        'risk_score': 'mean',
        'income': 'mean'
    }).round(2)
    
    st.dataframe(summary_stats, use_container_width=True)
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Expected Loss by Risk Segment")
        # expected_loss is already ensured by ensure_expected_loss() above
        loss_by_risk = df_filtered.groupby('risk_segment')['expected_loss'].sum()
        order = ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
        loss_ordered = [loss_by_risk.get(seg, 0) for seg in order]
        colors = ['#2ecc71', '#f39c12', '#e67e22', '#e74c3c']
        
        fig_loss = go.Figure(data=[
            go.Bar(
                x=order,
                y=loss_ordered,
                marker_color=colors,
                text=[f'${x/1e6:.1f}M' for x in loss_ordered],
                textposition='auto',
            )
        ])
        fig_loss.update_layout(
            xaxis_title="Risk Segment",
            yaxis_title="Expected Loss ($)",
            height=400,
            yaxis=dict(tickformat='$,.0f')
        )
        st.plotly_chart(fig_loss, use_container_width=True)
    
    with col2:
        st.markdown("#### Average Risk Score by Age Group")
        df_filtered['age_group'] = pd.cut(df_filtered['age'], 
                                          bins=[0, 30, 40, 50, 60, 100], 
                                          labels=['18-30', '31-40', '41-50', '51-60', '60+'])
        age_risk = df_filtered.groupby('age_group')['risk_score'].mean()
        
        fig_age = go.Figure(data=[
            go.Bar(
                x=age_risk.index,
                y=age_risk.values,
                marker_color='coral',
                text=[f'{x:.1f}' for x in age_risk.values],
                textposition='auto',
            )
        ])
        fig_age.update_layout(
            xaxis_title="Age Group",
            yaxis_title="Average Risk Score",
            height=400
        )
        st.plotly_chart(fig_age, use_container_width=True)
    
    # Top Risk Customers
    st.markdown("---")
    st.markdown("### Top 20 Highest Risk Customers")
    
    top_risk = df_filtered.nlargest(20, 'risk_score')[
        ['customer_id', 'risk_segment', 'risk_score', 'credit_score', 
         'loan_amount', 'income', 'loan_to_income_ratio']
    ]
    st.dataframe(top_risk, use_container_width=True)

# ============================================================================
# WORK PROCESS
# ============================================================================

elif page == "📋 Work Process":
    st.markdown('<div class="main-header">📋 Analysis Work Process</div>', unsafe_allow_html=True)
    
    st.markdown("""
    ## Complete Banking Risk Analysis Workflow
    
    This section documents the step-by-step process used to analyze banking risk.
    """)
    
    # Process Steps
    steps = [
        {
            "step": 1,
            "title": "Data Loading",
            "description": "Load the banking dataset from CSV file",
            "details": """
            - Load customer data including: customer_id, age, income, credit_score, 
              account_balance, loan_amount, loan_status, transaction_amount
            - Validate data structure and check for missing values
            - Display basic dataset statistics
            """,
            "code": """
            df = pd.read_csv('dataset/synthetic_banking_data.csv')
            print(f"Dataset shape: {df.shape}")
            print(df.info())
            """
        },
        {
            "step": 2,
            "title": "Data Cleaning",
            "description": "Clean and validate the dataset",
            "details": """
            - Check for missing values and handle them appropriately
            - Remove duplicate records
            - Validate data ranges:
              * Age: 18-100
              * Credit Score: 300-850
              * Income: Non-negative
              * Loan Amount: Non-negative
            - Standardize categorical variables (loan_status)
            """,
            "code": """
            # Remove duplicates
            df = df.drop_duplicates()
            
            # Validate age
            df = df[(df['age'] >= 18) & (df['age'] <= 100)]
            
            # Validate credit score
            df = df[(df['credit_score'] >= 300) & (df['credit_score'] <= 850)]
            """
        },
        {
            "step": 3,
            "title": "Exploratory Data Analysis (EDA)",
            "description": "Explore and understand the data",
            "details": """
            - Generate summary statistics for all numerical features
            - Analyze loan status distribution
            - Create age groups for demographic analysis
            - Calculate correlation matrix
            - Generate visualizations:
              * Loan status distribution
              * Age distribution
              * Credit score distribution
              * Income vs loan amount scatter
              * Correlation heatmap
            """,
            "code": """
            # Summary statistics
            print(df.describe())
            
            # Loan status distribution
            print(df['loan_status'].value_counts())
            
            # Correlation analysis
            correlation_matrix = df[['age', 'income', 'credit_score', 
                                     'loan_amount']].corr()
            """
        },
        {
            "step": 4,
            "title": "Calculate Risk Score",
            "description": "Calculate customer risk score using credit_score, income, and loan_amount",
            "details": """
            Risk Score Components (0-100):
            
            1. **Credit Score Component (0-50 points)**
               - Excellent (≥750): 0 points
               - Good (700-749): 10 points
               - Fair (650-699): 20 points
               - Poor (600-649): 30 points
               - Very Poor (<600): 50 points
            
            2. **Debt-to-Income Ratio Component (0-30 points)**
               - Ratio = Loan Amount / Income
               - Lower ratio = lower risk
            
            3. **Income Adequacy Component (0-20 points)**
               - Adequacy = Income / Loan Amount
               - Higher adequacy = lower risk
            
            Total Risk Score = Credit Risk + DTI Risk + Income Risk (capped at 100)
            """,
            "code": """
            def calculate_risk_score(credit_score, income, loan_amount):
                # Credit score component
                if credit_score >= 750:
                    credit_risk = 0
                elif credit_score >= 700:
                    credit_risk = 10
                # ... (other conditions)
                
                # DTI component
                loan_to_income = loan_amount / income
                if loan_to_income < 0.3:
                    dti_risk = 0
                # ... (other conditions)
                
                # Income adequacy component
                income_adequacy = income / loan_amount
                # ... (calculate income_risk)
                
                return min(credit_risk + dti_risk + income_risk, 100)
            """
        },
        {
            "step": 5,
            "title": "Rule-Based Risk Segmentation",
            "description": "Segment customers into risk groups using explicit rules",
            "details": """
            **LOW RISK:**
            - Credit Score ≥ 700
            - Loan-to-Income Ratio < 0.5
            - Income ≥ 1.5 × Loan Amount
            
            **VERY HIGH RISK:**
            - Credit Score < 600 OR
            - Loan-to-Income Ratio ≥ 1.0 OR
            - Income < 0.7 × Loan Amount
            
            **HIGH RISK:**
            - Credit Score < 650 OR
            - Loan-to-Income Ratio ≥ 0.7
            
            **MEDIUM RISK:**
            - All other cases
            """,
            "code": """
            def assign_risk_segment(credit_score, income, loan_amount):
                loan_to_income = loan_amount / income
                
                if (credit_score >= 700 and 
                    loan_to_income < 0.5 and 
                    income >= loan_amount * 1.5):
                    return 'Low Risk'
                
                if (credit_score < 600 or 
                    loan_to_income >= 1.0 or 
                    income < loan_amount * 0.7):
                    return 'Very High Risk'
                
                if (credit_score < 650 or 
                    loan_to_income >= 0.7):
                    return 'High Risk'
                
                return 'Medium Risk'
            """
        },
        {
            "step": 6,
            "title": "Calculate Loan Default Rate",
            "description": "Estimate default rates based on risk indicators",
            "details": """
            - Identify potential defaults based on:
              * Closed loans with credit score < 600
              * High debt-to-income ratios
            - Calculate default rate as percentage of total loans
            - Analyze default rates by risk segment
            """,
            "code": """
            df['is_default'] = 0
            df.loc[(df['loan_status'] == 'Closed') & 
                   (df['credit_score'] < 600), 'is_default'] = 1
            
            default_rate = (df['is_default'].sum() / 
                          len(df[df['loan_status'].isin(['Approved', 'Closed'])])) * 100
            """
        },
        {
            "step": 7,
            "title": "Portfolio Analysis",
            "description": "Analyze portfolio-level metrics",
            "details": """
            - Calculate total loan portfolio value
            - Identify portfolio at risk (High + Very High Risk)
            - Calculate expected loss estimates
            - Analyze risk concentration
            """,
            "code": """
            total_portfolio = df['loan_amount'].sum()
            portfolio_at_risk = df[df['risk_segment'].isin(
                ['High Risk', 'Very High Risk']
            )]['loan_amount'].sum()
            
            df['expected_loss'] = (df['loan_amount'] * 
                                 (df['risk_score'] / 100) * 0.1)
            total_expected_loss = df['expected_loss'].sum()
            """
        },
        {
            "step": 8,
            "title": "Visualization Creation",
            "description": "Create executive-level visualizations",
            "details": """
            Generate comprehensive dashboards:
            
            1. **Executive Dashboard:**
               - KPI cards (Portfolio, PAR %, Risk Score, Expected Loss)
               - Risk distribution pie chart
               - Portfolio value by risk segment
               - Risk score distribution
               - Credit vs loan bubble chart
               - Risk concentration heatmap
            
            2. **Risk Analysis Dashboard:**
               - Expected loss by segment
               - Risk by demographics
               - Top risk customers
            
            3. **Actionable Insights:**
               - Risk mitigation opportunities
               - Customer focus areas
            """,
            "code": """
            # Example: Risk distribution pie chart
            risk_counts = df['risk_segment'].value_counts()
            fig = px.pie(values=risk_counts.values, 
                        names=risk_counts.index)
            fig.show()
            """
        },
        {
            "step": 9,
            "title": "Export Results",
            "description": "Export analyzed data and visualizations",
            "details": """
            - Export enriched dataset with risk scores and segments
            - Save visualizations as high-resolution images
            - Generate summary statistics CSV
            - Create documentation
            """,
            "code": """
            # Export data
            df.to_csv('banking_data_with_risk_segmentation.csv', index=False)
            
            # Save visualizations
            fig.savefig('executive_dashboard.png', dpi=300)
            """
        }
    ]
    
    # Display steps
    for step_info in steps:
        with st.expander(f"Step {step_info['step']}: {step_info['title']}", expanded=False):
            st.markdown(f"**{step_info['description']}**")
            st.markdown(step_info['details'])
            with st.container():
                st.code(step_info['code'], language='python')
    
    # Process Flow Diagram
    st.markdown("---")
    st.markdown("### Process Flow Diagram")
    
    flow_diagram = """
    ```
    ┌─────────────────┐
    │  Load Dataset   │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │  Data Cleaning  │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │   EDA Analysis  │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Calculate Risk  │
    │     Score       │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Risk Segmentation│
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Default Rate    │
    │  Calculation    │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Portfolio       │
    │   Analysis      │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Visualization   │
    │   Creation      │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Export Results  │
    └─────────────────┘
    ```
    """
    st.markdown(flow_diagram)

# ============================================================================
# DATA EXPLORER
# ============================================================================

elif page == "🔍 Data Explorer":
    st.markdown('<div class="main-header">🔍 Data Explorer</div>', unsafe_allow_html=True)
    
    if not st.session_state.data_loaded:
        st.warning("⚠️ Please load data from the Home page first.")
        st.stop()
    
    df = st.session_state.df
    
    # Filters
    st.sidebar.markdown("### 🔍 Advanced Filters")
    
    risk_segments = st.sidebar.multiselect(
        "Risk Segments",
        ['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk'],
        default=['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk']
    )
    
    loan_statuses = st.sidebar.multiselect(
        "Loan Status",
        df['loan_status'].unique().tolist(),
        default=df['loan_status'].unique().tolist()
    )
    
    age_range = st.sidebar.slider("Age Range", 
                                  int(df['age'].min()), 
                                  int(df['age'].max()), 
                                  (int(df['age'].min()), int(df['age'].max())))
    
    income_range = st.sidebar.slider("Income Range ($)", 
                                     int(df['income'].min()), 
                                     int(df['income'].max()), 
                                     (int(df['income'].min()), int(df['income'].max())))
    
    # Apply filters
    df_filtered = df[
        (df['risk_segment'].isin(risk_segments)) &
        (df['loan_status'].isin(loan_statuses)) &
        (df['age'] >= age_range[0]) &
        (df['age'] <= age_range[1]) &
        (df['income'] >= income_range[0]) &
        (df['income'] <= income_range[1])
    ]
    
    st.info(f"📊 Showing {len(df_filtered):,} customers")
    
    # Data table
    st.markdown("### Data Table")
    
    columns_to_show = st.multiselect(
        "Select columns to display",
        df.columns.tolist(),
        default=['customer_id', 'risk_segment', 'risk_score', 'credit_score', 
                 'loan_amount', 'income', 'age', 'loan_status']
    )
    
    if columns_to_show:
        st.dataframe(df_filtered[columns_to_show], use_container_width=True, height=400)
    
    # Download button
    csv = df_filtered.to_csv(index=False)
    st.download_button(
        label="📥 Download Filtered Data as CSV",
        data=csv,
        file_name='filtered_banking_data.csv',
        mime='text/csv'
    )
    
    # Statistics
    st.markdown("### Filtered Data Statistics")
    st.dataframe(df_filtered.describe(), use_container_width=True)

# ============================================================================
# FOOTER
# ============================================================================

st.sidebar.markdown("---")
st.sidebar.markdown("### 📚 Resources")
st.sidebar.markdown("""
- [Visualization Guide](VISUALIZATION_RECOMMENDATIONS.md)
- [Power BI Formulas](POWER_BI_DAX_FORMULAS.md)
- [Risk Segmentation Rules](RISK_SEGMENTATION_RULES.md)
""")

st.sidebar.markdown("---")
st.sidebar.markdown("**Built with Streamlit** 🚀")
