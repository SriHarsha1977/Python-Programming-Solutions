students = {
    "Rahul": 85,
    "Amit": 72,
    "Kiran": 95
}

for name, marks in students.items():
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "Fail"

    print(name, marks, grade)
