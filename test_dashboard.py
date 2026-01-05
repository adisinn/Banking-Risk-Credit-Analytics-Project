"""
Simple test dashboard to debug blank page issue
"""
import streamlit as st

st.set_page_config(
    page_title="Test Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("🧪 Test Dashboard")
st.write("If you can see this, Streamlit is working!")

# Test imports
try:
    import pandas as pd
    st.success("✅ Pandas imported successfully")
except Exception as e:
    st.error(f"❌ Pandas import failed: {e}")

try:
    import plotly.express as px
    st.success("✅ Plotly imported successfully")
except Exception as e:
    st.error(f"❌ Plotly import failed: {e}")

# Test simple visualization
try:
    import pandas as pd
    import plotly.express as px
    
    # Create sample data
    df = pd.DataFrame({
        'x': [1, 2, 3, 4, 5],
        'y': [10, 20, 30, 40, 50]
    })
    
    fig = px.line(df, x='x', y='y', title='Test Chart')
    st.plotly_chart(fig)
    st.success("✅ Chart rendered successfully")
except Exception as e:
    st.error(f"❌ Chart rendering failed: {e}")
    import traceback
    st.code(traceback.format_exc())

st.info("If all tests pass, the main dashboard should work. Check the terminal for any errors.")
