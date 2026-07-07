from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("model/ticket_model.pkl")
tickets = pd.read_csv("dataset/tickets.csv")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    text = request.form["ticket"]

    category = model.predict([text])[0]

    solution = tickets[tickets["Category"] == category]["Solution"].iloc[0]

    return render_template(
        "index.html",
        category=category,
        solution=solution
    )

if __name__ == "__main__":
    app.run(debug=True)