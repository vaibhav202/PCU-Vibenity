const express = require('express');
const cors = require('cors');
const multer = require('multer');
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3001;
const PYTHON_API_URL = process.env.PYTHON_API_URL || 'http://localhost:5000';

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Configure multer for file uploads
const upload = multer({ 
  dest: 'uploads/',
  limits: { fileSize: 10 * 1024 * 1024 } // 10MB limit
});

// Ensure uploads directory exists
const uploadsDir = path.join(__dirname, 'uploads');
if (!fs.existsSync(uploadsDir)) {
  fs.mkdirSync(uploadsDir, { recursive: true });
}

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({ status: 'ok', message: 'Vibenity Node.js Backend is running' });
});

// Analyze goal endpoint - forwards to Python backend
app.post('/api/analyze-goal', async (req, res) => {
  try {
    const { goal } = req.body;
    
    if (!goal || typeof goal !== 'string') {
      return res.status(400).json({ error: 'Goal is required and must be a string' });
    }

    const response = await axios.post(`${PYTHON_API_URL}/api/analyze-goal`, {
      goal: goal.trim()
    });

    res.json(response.data);
  } catch (error) {
    console.error('Error forwarding to Python backend:', error.message);
    res.status(500).json({ 
      error: 'Failed to analyze goal',
      details: error.message 
    });
  }
});

// Generate charts endpoint - forwards to Python backend
app.post('/api/generate-charts', upload.single('data'), async (req, res) => {
  try {
    const { goal, chartType, constraints } = req.body;
    
    if (!goal || !chartType) {
      return res.status(400).json({ error: 'Goal and chartType are required' });
    }

    // Create form data for Python backend
    const formData = new FormData();
    formData.append('goal', goal);
    formData.append('chartType', chartType);
    formData.append('constraints', constraints);
    
    if (req.file) {
      formData.append('data', fs.createReadStream(req.file.path), {
        filename: req.file.originalname,
        contentType: req.file.mimetype
      });
    }

    const response = await axios.post(`${PYTHON_API_URL}/api/generate-charts`, formData, {
      headers: formData.getHeaders(),
      responseType: 'arraybuffer'
    });

    // Clean up uploaded file
    if (req.file) {
      fs.unlinkSync(req.file.path);
    }

    // Set response headers for file download
    res.setHeader('Content-Type', 'application/zip');
    res.setHeader('Content-Disposition', 'attachment; filename=vibenity-charts.zip');
    res.send(Buffer.from(response.data));
  } catch (error) {
    console.error('Error generating charts:', error.message);
    
    // Clean up uploaded file on error
    if (req.file && fs.existsSync(req.file.path)) {
      fs.unlinkSync(req.file.path);
    }
    
    res.status(500).json({ 
      error: 'Failed to generate charts',
      details: error.message 
    });
  }
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error('Error:', err);
  res.status(500).json({ error: 'Internal server error' });
});

app.listen(PORT, () => {
  console.log(`Node.js backend server running on port ${PORT}`);
  console.log(`Python API URL: ${PYTHON_API_URL}`);
});

