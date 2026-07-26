from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load Model and Scaler Artifacts
model = joblib.load('floods.save')
scaler = joblib.load('transform.save')

@app.route('/')
def home():
    """Renders the Landing Page."""
    return render_template('home.html')

@app.route('/predict_page')
def predict_page():
    """Renders the Flood Prediction Input Form."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Processes form inputs, transforms data, and predicts flood risk."""
    if request.method == 'POST':
        # Parse Form Data
        cloud_cover = float(request.form['cloud_cover'])
        annual_rain = float(request.form['annual_rain'])
        jan_feb = float(request.form['jan_feb'])
        mar_may = float(request.form['mar_may'])
        jun_sep = float(request.form['jun_sep'])

        # Format input as DataFrame matching training feature structure
        input_data = pd.DataFrame(
            [[cloud_cover, annual_rain, jan_feb, mar_may, jun_sep]],
            columns=['Cloud Cover', 'ANNUAL', 'Jan-Feb', 'Mar-May', 'Jun-Sep']
        )

        # Apply StandardScaler transformation
        scaled_input = scaler.transform(input_data)

        # Generate Prediction
        prediction = model.predict(scaled_input)[0]

        # Route to respective output screen
        if prediction == 1:
            return render_template('chance.html')
        else:
            return render_template('no_chance.html')

if __name__ == '__main__':
    app.run(debug=True)