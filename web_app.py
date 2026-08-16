from flask import Flask, render_template, request
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)

# Load dataset
data = pd.read_csv("students.csv")

# Features and target
X = data[["marks", "attendance", "study_hours"]]
y = data["performance"]

# Train ML model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    name = ""

    if request.method == "POST":
        name = request.form["name"]
        marks = int(request.form["marks"])
        attendance = int(request.form["attendance"])
        study_hours = int(request.form["study_hours"])

        new_student = pd.DataFrame({
            "marks": [marks],
            "attendance": [attendance],
            "study_hours": [study_hours]
        })

        prediction = model.predict(new_student)[0]

    return render_template(
        "index.html",
        prediction=prediction,
        name=name
    )


if __name__ == "__main__":
    app.run(debug=True)