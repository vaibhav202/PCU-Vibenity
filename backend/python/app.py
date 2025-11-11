from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import zipfile
import tempfile
import shutil
from recommendation_engine import RecommendationEngine
from chart_generator import ChartGenerator

app = Flask(__name__)
CORS(app)

# Initialize engines
recommendation_engine = RecommendationEngine()
chart_generator = ChartGenerator()

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'message': 'Vibenity Python Backend is running'})

@app.route('/api/analyze-goal', methods=['POST'])
def analyze_goal():
    try:
        data = request.get_json()
        goal = data.get('goal', '').strip()
        
        if not goal:
            return jsonify({'error': 'Goal is required'}), 400
        
        # Get recommendations
        recommendations = recommendation_engine.analyze(goal)
        
        return jsonify(recommendations)
    except Exception as e:
        print(f"Error analyzing goal: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-charts', methods=['POST'])
def generate_charts():
    temp_dir = None
    try:
        goal = request.form.get('goal', '')
        chart_type = request.form.get('chartType', '')
        constraints_json = request.form.get('constraints', '{}')
        
        # Get uploaded file if exists
        data_file = request.files.get('data')
        
        # Create temporary directory for outputs
        temp_dir = tempfile.mkdtemp()
        
        # Generate charts in all formats
        chart_generator.generate_all_formats(
            goal=goal,
            chart_type=chart_type,
            constraints_json=constraints_json,
            data_file=data_file,
            output_dir=temp_dir
        )
        
        # Create zip file
        zip_path = os.path.join(temp_dir, 'charts.zip')
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(temp_dir):
                for file in files:
                    if file != 'charts.zip':
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(file_path, temp_dir)
                        zipf.write(file_path, arcname)
        
        return send_file(
            zip_path,
            mimetype='application/zip',
            as_attachment=True,
            download_name='vibenity-charts.zip'
        )
    except Exception as e:
        print(f"Error generating charts: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500
    finally:
        # Clean up temporary directory
        if temp_dir and os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)

if __name__ == '__main__':
    # Download NLTK data if needed
    import nltk
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        print("Downloading NLTK punkt tokenizer...")
        nltk.download('punkt', quiet=True)
    try:
        nltk.data.find('taggers/averaged_perceptron_tagger')
    except LookupError:
        print("Downloading NLTK POS tagger...")
        nltk.download('averaged_perceptron_tagger', quiet=True)
    
    port = int(os.environ.get('PORT', 5000))
    print(f"🚀 Starting Vibenity Python Backend on port {port}...")
    app.run(host='0.0.0.0', port=port, debug=True)

