from flask import Flask, request, render_template
from werkzeug.utils import secure_filename
import os
from src.cnnClassifier.pipeline.prediction import PredictionPipeline


app = Flask(__name__)


@app.route('/')
def index():
    """Render the home page."""
    return render_template('index.html')


@app.route('/predict', methods=['POST', 'GET'])
def upload():
    """Handle image upload and prediction."""
    try:
        if request.method == 'POST':
            # Get the file from the request
            f = request.files['file']
            
            # Save the file
            filename = secure_filename(f.filename)
            upload_path = os.path.join('uploads', filename)
            os.makedirs('uploads', exist_ok=True)
            f.save(upload_path)
            
            # Make prediction
            prediction_pipeline = PredictionPipeline(upload_path)
            result = prediction_pipeline.predict()
            
            return render_template('index.html', 
                                 prediction=result['prediction'],
                                 confidence=result['confidence'],
                                 image_file=filename)
            
        return render_template('index.html')
        
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
