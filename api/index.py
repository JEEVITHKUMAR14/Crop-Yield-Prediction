from flask import Flask, request, render_template
import numpy as np
import pickle
import os
import sys

# Get the base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Add parent directory to path to import from parent
sys.path.insert(0, BASE_DIR)

app = Flask(__name__, 
            template_folder=os.path.join(BASE_DIR, 'templates'),
            static_folder=os.path.join(BASE_DIR, 'static'))

# Load models
try:
    dtr = pickle.load(open(os.path.join(BASE_DIR, 'dtr.pkl'), 'rb'))
    preprocessor = pickle.load(open(os.path.join(BASE_DIR, 'preprocessor.pkl'), 'rb'))
except Exception as e:
    print(f"Error loading models: {e}")
    dtr = None
    preprocessor = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route("/predict", methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            # Get form data and convert to appropriate types
            year = float(request.form['Year'])
            rainfall = float(request.form['average_rain_fall_mm_per_year'])
            pesticides = float(request.form['pesticides_tonnes'])
            temp = float(request.form['avg_temp'])
            area = request.form['Area']
            item = request.form['Item']

            # Create features in the correct order: [numeric cols, categorical cols]
            # Numeric: year, rainfall, pesticides, temp (columns 0-3)
            # Categorical: area, item (columns 4-5)
            features = np.array([[year, rainfall, pesticides, temp, area, item]], dtype=object)
            
            transformed_features = preprocessor.transform(features)
            prediction = dtr.predict(transformed_features).reshape(1, -1)

            return render_template('index.html', prediction=prediction[0][0])
        except Exception as e:
            import traceback
            error_msg = f"{str(e)}\n\nDebug: Check that Area and Item values match training data."
            return render_template('index.html', error=error_msg)

if __name__ == "__main__":
    app.run(debug=True)
