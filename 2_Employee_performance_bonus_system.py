employees = {
    "E101": {"name": "Amit", "salary": 60000, "rating": 4.5},
    "E102": {"name": "Riya", "salary": 50000, "rating": 3.8},
    "E103": {"name": "Rahul", "salary": 70000, "rating": 4.9},
    "E104": {"name": "Neha", "salary": 45000, "rating": 3.2}
}

report = {}

for emp_id, details in employees.items():

    salary = details["salary"]
    rating = details["rating"]

    # Bonus Calculation
    if rating >= 4.5:
        bonus_percent = 20
    elif rating >= 4.0:
        bonus_percent = 15
    elif rating >= 3.5:
        bonus_percent = 10
    else:
        bonus_percent = 5

    bonus = salary * bonus_percent / 100

    report[emp_id] = {
        "name": details["name"],
        "salary": salary,
        "rating": rating,
        "bonus_percent": bonus_percent,
        "bonus": bonus
    }

# Display Report
print("Employee Bonus Report\n")

for emp_id, info in report.items():
    print(f"Employee ID: {emp_id}")
    print(f"Name: {info['name']}")
    print(f"Salary: {info['salary']}")
    print(f"Rating: {info['rating']}")
    print(f"Bonus %: {info['bonus_percent']}%")
    print(f"Bonus Amount: {info['bonus']}")
    print("-" * 30)