employees = [
    {"name": "Sara", "age": 25, "salary": 50000},
    {"name": "Ali", "age": 30, "salary": 70000},
    {"name": "John", "age": 22, "salary": 40000},
]

# 1. Filter employees with salary > 50,000
high_salary = list(filter(lambda emp: emp["salary"] > 50000, employees))

# 2. Increase all employees’ salary by 10% using map
updated_employees = list(map(lambda emp: {**emp, "salary": emp["salary"] * 1.10}, employees))

# Print results
print("Employees with salary > 50,000:")
for emp in high_salary:
    print(emp)

print("\nUpdated Employees with 10% Salary Increase:")
for emp in updated_employees:
    print(emp)
