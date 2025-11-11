# Quick Start Guide

## Quick Setup (3 Steps)

### Step 1: Python Backend
```bash
cd backend/python

# Use setup script (recommended)
./setup.sh

# OR manual installation
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

python app.py
```
✅ Should see: "Running on http://0.0.0.0:5000"

**Troubleshooting:** If you get build errors, install system dependencies:
- Fedora: `sudo dnf install gcc python3-devel`
- Ubuntu/Debian: `sudo apt-get install build-essential python3-dev`

### Step 2: Node.js Backend
```bash
cd backend/node
npm install
npm start
```
✅ Should see: "Node.js backend server running on port 3001"

### Step 3: Frontend
```bash
cd frontend
npm install
npm run dev
```
✅ Should open automatically at http://localhost:3000 (powered by Vite)

## Testing the System

1. **Enter a goal**: Try "Show comparative sales across regions"
2. **View recommendations**: You'll see:
   - Recommended Chart Type: Bar Chart
   - Color Palette suggestions
   - Axis Scale recommendations
   - Labeling Focus guidelines
3. **Generate charts** (optional):
   - Upload a CSV/Excel/JSON file
   - Click "Generate Charts"
   - Download the ZIP file with PDF, XLSX, DOCX, PPTX formats

## Example Goals to Try

- "Show comparative sales across regions" → Bar Chart
- "Highlight growth trend over 5 years" → Line Chart
- "Show proportion of sales by category" → Pie Chart
- "Display relationship between price and sales" → Scatter Plot
- "Show distribution of customer ages" → Histogram

## Troubleshooting

### Port Already in Use
- Python backend (5000): Change PORT in Python or kill existing process
- Node.js backend (3001): Change PORT in server.js or kill existing process
- Frontend (3000): React will automatically use next available port

### Python Dependencies
If you get import errors:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Node Dependencies
If you get module errors:
```bash
cd backend/node
rm -rf node_modules package-lock.json
npm install
```

## Architecture

```
User Input (Goal)
    ↓
React Frontend (Port 3000)
    ↓
Node.js API (Port 3001) - Proxy/Middleware
    ↓
Python Backend (Port 5000) - NLP + Chart Generation
    ↓
Returns: Chart Type + Constraints + Generated Charts
```

