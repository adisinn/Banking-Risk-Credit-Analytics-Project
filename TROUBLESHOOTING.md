# Troubleshooting Guide

## Common Issues and Solutions

### Issue 1: 'streamlit' is not recognized

**Error Message:**
```
'streamlit' is not recognized as an internal or external command
```

**Solutions:**

#### Solution A: Install Dependencies First
Run the installation script:
```bash
install_dependencies.bat
```

#### Solution B: Manual Installation
```bash
python -m pip install streamlit plotly pandas numpy matplotlib seaborn
```

#### Solution C: Use Python Module Syntax
Instead of `streamlit run`, use:
```bash
python -m streamlit run streamlit_dashboard.py
```

---

### Issue 2: Python Not Found

**Error Message:**
```
'python' is not recognized as an internal or external command
```

**Solutions:**

1. **Install Python:**
   - Download from https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"
   - Restart your terminal after installation

2. **Verify Installation:**
   ```bash
   python --version
   ```
   Should show Python 3.8 or higher

3. **Alternative Command:**
   - Try `py` instead of `python`:
   ```bash
   py -m streamlit run streamlit_dashboard.py
   ```

---

### Issue 3: ModuleNotFoundError

**Error Message:**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**
```bash
python -m pip install -r requirements.txt
```

Or install individually:
```bash
python -m pip install streamlit plotly pandas numpy matplotlib seaborn
```

---

### Issue 4: Port Already in Use

**Error Message:**
```
Port 8501 is already in use
```

**Solutions:**

1. **Use Different Port:**
   ```bash
   python -m streamlit run streamlit_dashboard.py --server.port 8502
   ```

2. **Kill Existing Process:**
   - Windows: Find process using port 8501 and end it
   - Or restart your computer

---

### Issue 5: File Not Found

**Error Message:**
```
FileNotFoundError: banking_data_with_risk_segmentation.csv
```

**Solutions:**

1. **Ensure Data File Exists:**
   - Check if `banking_data_with_risk_segmentation.csv` exists in the project folder
   - OR ensure `dataset/synthetic_banking_data.csv` exists

2. **Generate Data File:**
   Run the risk segmentation script first:
   ```bash
   python rule_based_risk_segmentation.py
   ```

---

### Issue 6: Import Errors

**Error Message:**
```
ImportError: cannot import name 'calculate_risk_score'
```

**Solution:**
The dashboard will automatically calculate risk scores if the processed file doesn't exist. 
Make sure `dataset/synthetic_banking_data.csv` is available.

---

### Issue 7: Permission Denied (Linux/Mac)

**Error Message:**
```
Permission denied: run_dashboard.sh
```

**Solution:**
```bash
chmod +x run_dashboard.sh
./run_dashboard.sh
```

---

### Issue 8: Slow Performance

**Solutions:**

1. **Reduce Data Size:**
   - The dashboard automatically samples large datasets for scatter plots
   - For very large datasets, consider filtering before loading

2. **Clear Cache:**
   ```bash
   streamlit cache clear
   ```

---

## Step-by-Step Setup Verification

### Step 1: Check Python
```bash
python --version
```
Should show: Python 3.8.x or higher

### Step 2: Check pip
```bash
python -m pip --version
```

### Step 3: Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### Step 4: Verify Installation
```bash
python -c "import streamlit; import plotly; print('OK')"
```

### Step 5: Check Data Files
```bash
dir banking_data_with_risk_segmentation.csv
# OR
dir dataset\synthetic_banking_data.csv
```

### Step 6: Run Dashboard
```bash
python -m streamlit run streamlit_dashboard.py
```

---

## Alternative Installation Methods

### Using Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run streamlit_dashboard.py
```

### Using Conda

```bash
# Create conda environment
conda create -n banking-dashboard python=3.9
conda activate banking-dashboard

# Install dependencies
pip install -r requirements.txt

# Run dashboard
streamlit run streamlit_dashboard.py
```

---

## Getting Help

If you continue to experience issues:

1. **Check Python Version:**
   ```bash
   python --version
   ```

2. **Check Installed Packages:**
   ```bash
   pip list
   ```

3. **Verify File Locations:**
   - Ensure all files are in the same directory
   - Check file paths are correct

4. **Check Error Messages:**
   - Read the full error message
   - Look for specific module or file names

5. **Try Manual Installation:**
   ```bash
   python -m pip install streamlit
   python -m pip install plotly
   python -m pip install pandas
   python -m pip install numpy
   python -m pip install matplotlib
   python -m pip install seaborn
   ```

---

## Quick Fix Commands

**Windows:**
```bash
python -m pip install --upgrade pip
python -m pip install streamlit plotly pandas numpy matplotlib seaborn
python -m streamlit run streamlit_dashboard.py
```

**Linux/Mac:**
```bash
python3 -m pip install --upgrade pip
python3 -m pip install streamlit plotly pandas numpy matplotlib seaborn
python3 -m streamlit run streamlit_dashboard.py
```

---

## Still Having Issues?

1. Make sure you're in the correct directory:
   ```bash
   cd C:\Users\KIIT\Desktop\dataproject
   ```

2. Try running Python directly:
   ```bash
   python
   >>> import streamlit
   >>> exit()
   ```

3. Check if multiple Python versions are installed:
   ```bash
   where python
   ```

4. Use full path to Python if needed:
   ```bash
   C:\Python39\python.exe -m streamlit run streamlit_dashboard.py
   ```
