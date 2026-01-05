# Fixing Blank White Page Issue

## Common Causes and Solutions

### 1. Check Browser Console for JavaScript Errors

**Steps:**
1. Open browser Developer Tools (F12)
2. Go to Console tab
3. Look for red error messages
4. Check Network tab for failed requests

### 2. Check Terminal/Command Prompt for Python Errors

**Look for:**
- Import errors
- File not found errors
- Syntax errors
- Traceback messages

### 3. Test with Simple Dashboard First

Run the test dashboard to verify Streamlit works:
```bash
python -m streamlit run test_dashboard.py
```

If this works, the issue is in the main dashboard code.

### 4. Common Issues and Fixes

#### Issue: Import Errors
**Symptom:** Blank page, errors in terminal
**Fix:**
```bash
python -m pip install streamlit plotly pandas numpy matplotlib seaborn
```

#### Issue: Data File Not Found
**Symptom:** Blank page, FileNotFoundError in terminal
**Fix:**
- Ensure `banking_data_with_risk_segmentation.csv` exists
- OR ensure `dataset/synthetic_banking_data.csv` exists
- Run: `python rule_based_risk_segmentation.py` to generate the file

#### Issue: JavaScript Errors
**Symptom:** Blank page, errors in browser console
**Fix:**
- Clear browser cache
- Try different browser
- Check if ad blockers are interfering

#### Issue: Port Conflicts
**Symptom:** Page loads but shows error
**Fix:**
```bash
python -m streamlit run streamlit_dashboard.py --server.port 8502
```

### 5. Step-by-Step Debugging

#### Step 1: Verify Streamlit Installation
```bash
python -c "import streamlit; print(streamlit.__version__)"
```

#### Step 2: Test Simple Dashboard
```bash
python -m streamlit run test_dashboard.py
```

#### Step 3: Check Data Files
```bash
dir banking_data_with_risk_segmentation.csv
dir dataset\synthetic_banking_data.csv
```

#### Step 4: Run with Error Display
```bash
python -m streamlit run streamlit_dashboard.py --logger.level=debug
```

#### Step 5: Check for Syntax Errors
```bash
python -m py_compile streamlit_dashboard.py
```

### 6. Quick Fixes

#### Fix 1: Clear Streamlit Cache
```bash
python -m streamlit cache clear
```

#### Fix 2: Reinstall Dependencies
```bash
python -m pip uninstall streamlit plotly -y
python -m pip install streamlit plotly pandas numpy matplotlib seaborn
```

#### Fix 3: Try Different Browser
- Chrome
- Firefox
- Edge

#### Fix 4: Disable Browser Extensions
- Ad blockers
- Privacy extensions
- Security extensions

### 7. Check These Files Exist

Required files:
- ✅ `streamlit_dashboard.py`
- ✅ `banking_data_with_risk_segmentation.csv` OR `dataset/synthetic_banking_data.csv`
- ✅ `requirements.txt`

### 8. Manual Testing

Create a minimal test:
```python
import streamlit as st
st.title("Test")
st.write("Hello World")
```

Save as `minimal_test.py` and run:
```bash
python -m streamlit run minimal_test.py
```

If this works, gradually add features to find the issue.

### 9. Check Terminal Output

When you run the dashboard, the terminal should show:
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

If you see errors instead, fix those first.

### 10. Common Error Messages

**"ModuleNotFoundError"**
→ Install missing module: `python -m pip install <module>`

**"FileNotFoundError"**
→ Check file paths and ensure files exist

**"SyntaxError"**
→ Check Python syntax in the file

**"AttributeError"**
→ Check if you're using correct Streamlit API

### 11. Browser-Specific Issues

**Chrome:**
- Clear cache: Ctrl+Shift+Delete
- Disable extensions
- Try incognito mode

**Firefox:**
- Clear cache: Ctrl+Shift+Delete
- Disable add-ons
- Try private browsing

**Edge:**
- Clear browsing data
- Disable extensions

### 12. Still Not Working?

1. **Check Python Version:**
   ```bash
   python --version
   ```
   Should be 3.8+

2. **Reinstall Streamlit:**
   ```bash
   python -m pip uninstall streamlit
   python -m pip install streamlit
   ```

3. **Try Fresh Installation:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install streamlit plotly pandas numpy matplotlib seaborn
   streamlit run streamlit_dashboard.py
   ```

4. **Check File Encoding:**
   - Ensure file is saved as UTF-8
   - No special characters in file path

5. **Check File Permissions:**
   - Ensure you have read/write permissions
   - Try running as administrator

### 13. Get Help

If still not working, provide:
1. Python version: `python --version`
2. Streamlit version: `python -c "import streamlit; print(streamlit.__version__)"`
3. Error messages from terminal
4. Error messages from browser console (F12)
5. Operating system

---

## Quick Test Commands

```bash
# Test 1: Check Python
python --version

# Test 2: Check Streamlit
python -c "import streamlit; print('OK')"

# Test 3: Run test dashboard
python -m streamlit run test_dashboard.py

# Test 4: Run main dashboard
python -m streamlit run streamlit_dashboard.py
```
