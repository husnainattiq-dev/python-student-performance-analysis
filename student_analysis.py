
# ==========================================
# STUDENT PERFORMANCE & DATA ANALYSIS SYSTEM
# ==========================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Variables, Print & Operators
university = "UCP"
total_students = 3
passing_marks = 50
print("\n===== STUDENT MANAGEMENT SYSTEM =====")
print("University:", university)

# 2. List, Tuple & Set
subjects = ["Python", "Database", "Math"]
subjects.append("English")
subjects.remove("English")
print("Subjects:", subjects)
print("First two subjects:", subjects[:2])
print("Last subject:", subjects[-1])

# Tuple
grading = ("A", "B", "C", "D", "F")
print("Total Grades:", len(grading))
print("Grade A Position:", grading.index("A"))
print("Grade A Count:", grading.count("A"))

# Set Operations
python_students = {"Ali", "Ahmed", "Usman"}
database_students = {"Ahmed", "Hassan", "Ali"}
print("All Students:", python_students | database_students)
print("Common Students:", python_students & database_students)
print("Only Python:", python_students - database_students)

# 3. Dictionary & List
students = []

# 4. Functions & Parameters
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= passing_marks:
        return "D"
    else:
        return "F"
def calculate_average(marks):
    return sum(marks) / len(marks)
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number!")

# 5. While Loop, Input & Type Conversion
while len(students) < total_students:
    name = input("\nEnter Student Name (or exit): ").strip()
    if name.lower() == "exit":
        break
    if not name:
        print("Name cannot be empty!")
        continue
    marks = []

    # 6. Nested For Loop
    for subject in subjects:
        while True:
            score = get_number(f"Enter {subject} Marks (0-100): ")
            if 0 <= score <= 100:
                marks.append(score)
                break
            else:
                print("Marks must be between 0 and 100!")

    # 7. List Methods
    marks.sort()
    highest = max(marks)
    lowest = min(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)

    # 8. Relational & Logical Operators
    if average >= 85 and lowest >= passing_marks:
        scholarship = "Eligible"
    elif average >= 70 or highest >= 90:
        scholarship = "Under Consideration"
    else:
        scholarship = "Not Eligible"

    # 9. Dictionary
    student = {
        "Name": name.title(),
        "Marks": marks.copy(),
        "Average": round(average, 2),
        "Highest": highest,
        "Lowest": lowest,
        "Grade": grade,
        "Scholarship": scholarship
    }

    students.append(student)
    print("\nStudent Added Successfully!")
    print(student)
else:
    print("\nStudent Entry Loop Completed!")

# 10. For Loop & Loop Else
search_name = input("\nSearch Student Name: ").strip().title()
for student in students:
    if student["Name"] == search_name:
        print("\nStudent Found:", student)
        break
else:
    print("Student Not Found!")

# 11. NumPy
if students:
    marks_array = np.array([s["Marks"] for s in students])
    print("\n===== NUMPY ANALYSIS =====")
    print("All Marks:\n", marks_array)
    print("Average Marks:", np.mean(marks_array))
    print("Highest Marks:", np.max(marks_array))
    print("Lowest Marks:", np.min(marks_array))
    print("Total Marks:", np.sum(marks_array))
    print("Subject-wise Average:", np.mean(marks_array, axis=0))

    # 12. Pandas
    df = pd.DataFrame(students)
    print("\n===== PANDAS DATAFRAME =====")
    print(df.to_string(index=False))
    print("\nData Information:")
    print(df.info())
    print("\nStatistical Summary:")
    print(df[["Average", "Highest", "Lowest"]].describe())

    # Filtering
    print("\nStudents with Average >= 70:")
    print(df[df["Average"] >= 70])

    # Sorting
    print("\nRanking:")
    print(df.sort_values("Average", ascending=False))

    # 13. Matplotlib
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    plt.bar(df["Name"], df["Average"], color="green")
    plt.title("Student Average Marks")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")
    plt.subplot(1, 2, 2)
    subject_average = np.mean(marks_array, axis=0)
    plt.plot(subjects, subject_average, marker="o")
    plt.title("Subject Performance")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")
    plt.grid()
    plt.tight_layout()
    plt.savefig("student_analysis.png")
    plt.show()

    # Save Data
    df.to_csv("student_records.csv", index=False)
    print("\nAnalysis Completed!")
    print("CSV and Graph Saved Successfully.")

else:
    print("\nNo Student Records Available!")
