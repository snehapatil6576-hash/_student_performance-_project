import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("students.csv")

# Features and target
X = data[["marks", "attendance", "study_hours"]]
y = data["performance"]

# Train model using complete dataset
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Get new student details
name = input("Enter student name: ")
marks = int(input("Enter marks: "))
attendance = int(input("Enter attendance: "))
study_hours = int(input("Enter study hours per day: "))

# Make prediction
new_student = pd.DataFrame({
    "marks": [marks],
    "attendance": [attendance],
    "study_hours": [study_hours]
})

prediction = model.predict(new_student)[0]

# Display result
print("\n--- Student Performance Prediction ---")
print("Name:", name)
print("Marks:", marks)
print("Attendance:", attendance, "%")
print("Study Hours:", study_hours)
print("Predicted Performance:", prediction)