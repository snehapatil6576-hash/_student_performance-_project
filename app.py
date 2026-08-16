import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load dataset
data = pd.read_csv("students.csv")

X = data[["marks", "attendance", "study_hours"]]
y = data["performance"]

# Train ML model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)


def predict_performance():
    try:
        name = name_entry.get().strip()
        marks = int(marks_entry.get())
        attendance = int(attendance_entry.get())
        study_hours = int(study_hours_entry.get())

        if not name:
            messagebox.showwarning("Warning", "Please enter student name.")
            return

        if not 0 <= marks <= 100:
            messagebox.showwarning("Warning", "Marks must be between 0 and 100.")
            return

        if not 0 <= attendance <= 100:
            messagebox.showwarning(
                "Warning",
                "Attendance must be between 0 and 100."
            )
            return

        if study_hours < 0:
            messagebox.showwarning(
                "Warning",
                "Study hours cannot be negative."
            )
            return

        new_student = pd.DataFrame({
            "marks": [marks],
            "attendance": [attendance],
            "study_hours": [study_hours]
        })

        prediction = model.predict(new_student)[0]

        result_label.config(
            text=f"Predicted Performance\n{prediction}"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers."
        )


# Main window
root = tk.Tk()
root.title("Student Performance Prediction")
root.geometry("550x600")
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="Student Performance Prediction",
    font=("Arial", 22, "bold")
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Machine Learning Based Prediction System",
    font=("Arial", 11)
)
subtitle.pack(pady=5)


# Input frame
frame = tk.Frame(root)
frame.pack(pady=25)


tk.Label(
    frame,
    text="Student Name",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10, pady=10, sticky="w")

name_entry = tk.Entry(frame, width=30, font=("Arial", 12))
name_entry.grid(row=0, column=1, padx=10, pady=10)


tk.Label(
    frame,
    text="Marks",
    font=("Arial", 12)
).grid(row=1, column=0, padx=10, pady=10, sticky="w")

marks_entry = tk.Entry(frame, width=30, font=("Arial", 12))
marks_entry.grid(row=1, column=1, padx=10, pady=10)


tk.Label(
    frame,
    text="Attendance (%)",
    font=("Arial", 12)
).grid(row=2, column=0, padx=10, pady=10, sticky="w")

attendance_entry = tk.Entry(frame, width=30, font=("Arial", 12))
attendance_entry.grid(row=2, column=1, padx=10, pady=10)


tk.Label(
    frame,
    text="Study Hours",
    font=("Arial", 12)
).grid(row=3, column=0, padx=10, pady=10, sticky="w")

study_hours_entry = tk.Entry(frame, width=30, font=("Arial", 12))
study_hours_entry.grid(row=3, column=1, padx=10, pady=10)


# Predict button
predict_button = tk.Button(
    root,
    text="Predict Performance",
    command=predict_performance,
    font=("Arial", 13, "bold"),
    padx=20,
    pady=10
)
predict_button.pack(pady=20)


# Result
result_label = tk.Label(
    root,
    text="Prediction will appear here",
    font=("Arial", 16, "bold")
)
result_label.pack(pady=25)


# Footer
footer = tk.Label(
    root,
    text="Student Performance Prediction using Machine Learning",
    font=("Arial", 9)
)
footer.pack(side="bottom", pady=15)


root.mainloop()