name = input("Enter student name: ")
marks = int(input("Enter student marks: "))
attendance = int(input("Enter student attendance: "))
study_hours = int(input("Enter study hours per day: "))

# Performance score calculation
study_score = min(study_hours * 10, 100)

performance_score = (
    marks * 0.60
    + attendance * 0.20
    + study_score * 0.20
)

# Performance prediction
if performance_score >= 75:
    performance = "Excellent"
elif performance_score >= 50:
    performance = "Average"
else:
    performance = "Needs Improvement"

print("\n--- Student Details ---")
print("Name:", name)
print("Marks:", marks)
print("Attendance:", attendance, "%")
print("Study Hours:", study_hours)
print("Performance Score:", round(performance_score, 2))
print("Performance:", performance)