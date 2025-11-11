# Vibenity - Data Visualization Recommendation System

A comprehensive tool that helps analysts create effective data visualizations by recommending the best chart types and design constraints based on their data goals.

## Features

- **NLP-based Goal Analysis**: Understands user's data visualization goals
- **Smart Chart Recommendations**: Suggests the most effective chart type based on the goal
- **Design Constraints**: Provides 3 key visual design constraints (color palette, axis scale, labeling focus)
- **Multi-format Export**: Generates charts in PDF, XLSX, DOCX, and PPTX formats

## Project Structure

```
vibenity/
├── frontend/          # React + Tailwind CSS frontend
├── backend/
│   ├── node/         # Node.js API server
│   └── python/       # Python NLP and chart generation engine
└── README.md
```

## Setup Instructions

### Prerequisites
- Node.js (v14 or higher)
- Python (v3.8 or higher)
- npm or yarn

### 1. Python Backend Setup (Start this first)
```bash
cd backend/python

# Option 1: Use the setup script (recommended)
./setup.sh

# Option 2: Manual installation
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

python app.py
```
The Python backend will run on `http://localhost:5000`

**Troubleshooting:** If you encounter build errors:

1. **Install system dependencies:**
   ```bash
   # Fedora/RHEL
   ./install-deps.sh
   # OR manually: sudo dnf install gcc python3-devel
   
   # Debian/Ubuntu
   sudo apt-get install build-essential python3-dev
   
   # macOS
   xcode-select --install
   ```

2. **Then run the setup script:**
   ```bash
   ./setup.sh
   ```

3. **See `backend/python/TROUBLESHOOTING.md` for more help**

### 2. Node.js Backend Setup
```bash
cd backend/node
npm install
npm start
```
The Node.js backend will run on `http://localhost:3001`

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
The frontend will run on `http://localhost:3000` and open automatically in your browser.

**Note:** The frontend uses Vite for fast development. Use `npm run dev` for development and `npm run build` for production builds.

## Usage

1. **Enter Your Data Goal**: Type your visualization goal (e.g., "Show comparative sales across regions", "Highlight growth trend over 5 years")
2. **Get Recommendations**: The system will analyze your goal and recommend:
   - The most effective chart type
   - Color palette suggestions
   - Axis scale recommendations
   - Labeling focus guidelines
3. **Upload Data (Optional)**: Upload your data file (CSV, Excel, or JSON format)
4. **Generate Charts**: Click "Generate Charts" to create visualizations in PDF, XLSX, DOCX, and PPTX formats

## How It Works

### NLP Processing
The system uses natural language processing to understand your data visualization goal by:
- Analyzing keywords and context
- Matching patterns to chart types
- Using weighted scoring for recommendations

### Recommendation Engine
- **Rule-based matching**: Identifies chart types based on goal keywords
- **Weight ranking**: Scores different chart types to find the best match
- **Context awareness**: Considers the specific context of your goal

### Design Constraints
For each recommended chart type, the system provides:
1. **Color Palette**: Tailored color schemes for optimal visual communication
2. **Axis Scale**: Recommendations for appropriate scaling and labeling
3. **Labeling Focus**: Guidelines for effective data labeling

### Chart Generation
When you provide data, the system automatically:
- Generates the recommended chart type
- Applies the design constraints
- Exports to multiple formats (PDF, XLSX, DOCX, PPTX)
- Creates a downloadable ZIP file with all formats

