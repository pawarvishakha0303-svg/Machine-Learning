from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("model/house_price_linear_regression.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    bedrooms = float(request.form["bedrooms"])
    bathrooms = float(request.form["bathrooms"])
    sqft_living = float(request.form["sqft_living"])
    sqft_lot = float(request.form["sqft_lot"])
    floors = float(request.form["floors"])
    waterfront = float(request.form["waterfront"])
    view = float(request.form["view"])
    condition = float(request.form["condition"])
    sqft_above = float(request.form["sqft_above"])
    sqft_basement = float(request.form["sqft_basement"])
    yr_built = float(request.form["yr_built"])
    yr_renovated = float(request.form["yr_renovated"])

    features = [[
        bedrooms,
        bathrooms,
        sqft_living,
        sqft_lot,
        floors,
        waterfront,
        view,
        condition,
        sqft_above,
        sqft_basement,
        yr_built,
        yr_renovated
    ]]

    prediction = model.predict(features)

    price = round(prediction[0], 2)

    return render_template(
        "index.html",
        prediction=price
    )


if __name__ == "__main__":
    app.run(debug=True)