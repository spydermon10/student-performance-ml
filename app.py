from flask import Flask, render_template, request
from model import load_model

app = Flask(__name__)
model = load_model()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    hours = float(request.form["hours"])
    attendance = float(request.form["attendance"])
    income = float(request.form["income"])
    previous = float(request.form["previous"])

    data = [[hours, attendance, income, previous]]
    prediction = model.predict(data)[0]

    if prediction == 1:
        result = "PASS"
        color = "green"
    else:
        result = "FAIL"
        color = "red"

    return render_template("result.html", result=result, color=color)

if __name__ == "__main__":
    app.run(debug=True)
