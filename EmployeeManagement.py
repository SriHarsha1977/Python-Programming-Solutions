class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

employees = [
    Employee("Rahul", 30000),
    Employee("Amit", 35000),
    Employee("Kiran", 40000)
]

for employee in employees:
    employee.display()
