from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    present_price = float(request.form['present_price'])
    kms_driven = int(request.form['kms_driven'])
    owner = int(request.form['owner'])
    car_age = int(request.form['car_age'])

    fuel = request.form['fuel']
    seller = request.form['seller']
    transmission = request.form['transmission']

    # Create input dictionary
    input_data = {
        'Present_Price': present_price,
        'Driven_kms': kms_driven,
        'Owner': owner,
        'Car_Age': car_age,

        'Fuel_Type_Diesel': 1 if fuel == 'Diesel' else 0,
        'Fuel_Type_Petrol': 1 if fuel == 'Petrol' else 0,

        'Selling_type_Individual': 1 if seller == 'Individual' else 0,

        'Transmission_Manual': 1 if transmission == 'Manual' else 0
    }

    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)[0]

    return render_template(
        "index.html",
        prediction=round(prediction, 2)
    )

if __name__ == "__main__":
    app.run(debug=True)