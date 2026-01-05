"""
Diagnostic script to check dashboard setup
"""
import sys
import os

print("=" * 60)
print("Dashboard Diagnostic Tool")
print("=" * 60)
print()

# Check Python version
print("1. Checking Python version...")
print(f"   Python: {sys.version}")
if sys.version_info < (3, 8):
    print("   WARNING: Python 3.8+ recommended")
else:
    print("   OK: Python version OK")
print()

# Check required modules
print("2. Checking required modules...")
modules = ['streamlit', 'pandas', 'numpy', 'plotly', 'matplotlib', 'seaborn']
missing = []

for module in modules:
    try:
        __import__(module)
        print(f"   OK: {module}")
    except ImportError:
        print(f"   ERROR: {module} - NOT INSTALLED")
        missing.append(module)

if missing:
    print()
    print(f"   Missing modules: {', '.join(missing)}")
    print(f"   Install with: python -m pip install {' '.join(missing)}")
else:
    print("   OK: All modules installed")
print()

# Check data files
print("3. Checking data files...")

files_to_check = [
    'banking_data_with_risk_segmentation.csv',
    'dataset/synthetic_banking_data.csv',
    'streamlit_dashboard.py'
]

for file in files_to_check:
    if os.path.exists(file):
        size = os.path.getsize(file)
        print(f"   OK: {file} ({size:,} bytes)")
    else:
        print(f"   ERROR: {file} - NOT FOUND")

print()

# Check Streamlit version
print("4. Checking Streamlit version...")
try:
    import streamlit as st
    print(f"   OK: Streamlit {st.__version__}")
except Exception as e:
    print(f"   ERROR: {e}")

print()

# Test imports from dashboard
print("5. Testing dashboard imports...")
try:
    import pandas as pd
    import numpy as np
    import plotly.express as px
    import plotly.graph_objects as go
    print("   OK: All imports successful")
except Exception as e:
    print(f"   ERROR: Import error: {e}")

print()

# Check for syntax errors
print("6. Checking for syntax errors...")
try:
    with open('streamlit_dashboard.py', 'r', encoding='utf-8') as f:
        code = f.read()
    compile(code, 'streamlit_dashboard.py', 'exec')
    print("   OK: No syntax errors found")
except SyntaxError as e:
    print(f"   ERROR: Syntax error: {e}")
except Exception as e:
    print(f"   WARNING: Could not check: {e}")

print()
print("=" * 60)
print("Diagnostic Complete!")
print("=" * 60)
print()
print("Next steps:")
if missing:
    print(f"1. Install missing modules: python -m pip install {' '.join(missing)}")
print("2. Run test dashboard: python -m streamlit run test_dashboard.py")
print("3. If test works, run main dashboard: python -m streamlit run streamlit_dashboard.py")
print()
