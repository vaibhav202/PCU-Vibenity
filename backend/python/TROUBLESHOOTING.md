# Python Backend Troubleshooting Guide

## Common Issues and Solutions

### 1. Pip Subprocess Build Dependencies Error

**Error Message:**
```
ERROR: pip subprocess to install build dependencies
```

**Solution:**

#### Step 1: Install System Build Dependencies

**Fedora/RHEL:**
```bash
sudo dnf install gcc python3-devel python3-pip
```

**Debian/Ubuntu:**
```bash
sudo apt-get update
sudo apt-get install build-essential python3-dev python3-pip
```

**macOS:**
```bash
xcode-select --install
```

#### Step 2: Upgrade Build Tools
```bash
python3 -m pip install --upgrade pip setuptools wheel
```

#### Step 3: Install Requirements
```bash
# Use the setup script
./setup.sh

# OR manually
pip install -r requirements.txt
```

### 2. Package-Specific Build Errors

If a specific package fails, try installing it individually:

```bash
# Example: If numpy fails
pip install numpy --no-cache-dir

# If scikit-learn fails
pip install scikit-learn --no-cache-dir
```

### 3. Network/Download Issues

If you encounter download timeouts:

```bash
# Increase timeout
pip install --default-timeout=100 -r requirements.txt

# Or use a different index
pip install -i https://pypi.org/simple/ -r requirements.txt
```

### 4. Permission Errors

If you get permission errors:

```bash
# Use --user flag
pip install --user -r requirements.txt

# OR use a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 5. Python Version Compatibility

Ensure you're using Python 3.8 or higher:
```bash
python3 --version
```

If you have multiple Python versions, use:
```bash
python3.11 -m pip install -r requirements.txt
```

### 6. Virtual Environment (Recommended)

Using a virtual environment prevents conflicts:

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Linux/macOS
# OR
venv\Scripts\activate     # Windows

# Install dependencies
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

# Run the app
python app.py
```

### 7. Missing NLTK Data

If NLTK-related errors occur, the app will auto-download required data on first run. If that fails:

```python
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
```

### 8. UTF-8 Decode Errors (e.g., byte 0x84)

If you see an error like `UnicodeDecodeError: 'utf-8' codec can't decode byte 0x84`, your data file uses a different character encoding.

**Solution:** The backend now automatically retries CSV parsing with multiple encodings (`utf-8`, `utf-8-sig`, `latin1`, `cp1252`) and falls back to a safe replacement decoder. Simply re-upload the file—no manual fixes needed. If the file still fails, try saving it as UTF-8 (e.g., in Excel: Save As → CSV UTF-8).

## Quick Fix Commands

```bash
# Full reset (Fedora/RHEL)
sudo dnf install gcc python3-devel python3-pip
python3 -m pip install --upgrade pip setuptools wheel
cd backend/python
./setup.sh
```

## Still Having Issues?

1. Check Python version: `python3 --version` (should be 3.8+)
2. Check pip version: `pip3 --version`
3. Try installing packages one by one to identify the problematic package
4. Check system logs: `journalctl -xe` (Linux)
5. Ensure you have internet connectivity for package downloads

