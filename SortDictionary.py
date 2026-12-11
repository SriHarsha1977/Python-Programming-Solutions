marks = {
    "Rahul": 85,
    "Amit": 70,
    "Kiran": 95,
    "Arun": 80
}

result = dict(sorted(marks.items(), key=lambda x: x[1]))

print(result)
