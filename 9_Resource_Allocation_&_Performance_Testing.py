organization = {
    "employees": {
        "E101": {
            "name": "Amit",
            "skills": ["Python", "SQL"],
            "projects": {
                "P1": {"hours": 120, "rating": 4.5},
                "P2": {"hours": 60, "rating": 4.0}
            }
        },
        "E102": {
            "name": "Ankita",
            "skills": ["Python", "SQL"],
            "projects": {
                "P1": {"hours": 100, "rating": 4.2},
                "P2": {"hours": 80, "rating": 4.6}
            }
        }
    },

    "projects": {
        "P1": {"name": "AI Platform", "budget": 500000},
        "P2": {"name": "Data Migration", "budget": 200000}
    }
}


# A. Add Employee
def add_employee(emp_id, name, skills, projects):
    if emp_id in organization["employees"]:
        print("Employee already exists")
    else:
        organization["employees"][emp_id] = {
            "name": name,
            "skills": list(set(skills)),  # Remove duplicates
            "projects": projects
        }


add_employee(
    "E104",
    "Kali",
    ["Python", "SQL"],
    {
        "P1": {"hours": 150, "rating": 4.8}
    }
)

print(organization["employees"]["E104"])
print("-----------Successfully Added Employee----------------")


# A. Update Employee Skills
def update_employee(emp_id, new_skills):

    if emp_id not in organization["employees"]:
        print("Invalid Employee ID")
        return

    current_skills = organization["employees"][emp_id]["skills"]

    for skill in new_skills:
        if skill not in current_skills:
            current_skills.append(skill)

    print("Skills Updated Successfully")


update_employee("E102", ["Azure", "Data Lake"])

print(organization["employees"]["E102"]["skills"])
print("-------------Updated Employee Successfully----------------")


# B. Assign Project
def assign_project(emp_id, project_id, hours, rating):

    try:
        employee = organization["employees"].get(emp_id)

        if not employee:
            raise ValueError("Invalid Employee ID")

        employee["projects"][project_id] = {
            "hours": hours,
            "rating": rating
        }

        print("Project Assigned Successfully")

    except Exception as e:
        print("Error:", e)


assign_project("E104", "P2", 100, 4.5)


# C. Calculate Performance Score
def performance_score(emp_id):

    employee = organization["employees"].get(emp_id)

    if not employee:
        return 0

    total_hours = 0
    weighted_score = 0

    for project in employee["projects"].values():

        total_hours += project["hours"]
        weighted_score += project["hours"] * project["rating"]

    if total_hours == 0:
        return 0

    return round(weighted_score / total_hours, 2)


print("\nPerformance Score E101:",
      performance_score("E101"))


# D. Find Top Performer
def top_performer():

    scores = {
        emp_id: performance_score(emp_id)
        for emp_id in organization["employees"]
    }

    top_emp = max(scores, key=scores.get)

    print(
        f"\nTop Performer: {top_emp}"
        f" ({organization['employees'][top_emp]['name']})"
        f" → Score: {scores[top_emp]}"
    )


top_performer()


# E. Skill Based Search
def skill_search(required_skills):

    result = []

    for emp_id, emp in organization["employees"].items():

        if (all(skill in emp["skills"]
                for skill in required_skills)
                and len(emp["projects"]) > 0):
            result.append(emp_id)

    return result


print("\nEmployees with skills [Python, SQL]:")

for emp in skill_search(["Python", "SQL"]):
    print(emp)


# F. Project Utilization Report
def project_report():

    print("\nProject Report")

    for project_id in organization["projects"]:

        total_hours = 0
        total_rating = 0
        employee_count = 0

        for emp in organization["employees"].values():

            if project_id in emp["projects"]:

                p = emp["projects"][project_id]

                total_hours += p["hours"]
                total_rating += p["rating"]
                employee_count += 1

        avg_rating = (
            round(total_rating / employee_count, 2)
            if employee_count > 0 else 0
        )

        print(
            f"{project_id} → "
            f"Total Hours: {total_hours}, "
            f"Avg Rating: {avg_rating}, "
            f"Employees: {employee_count}"
        )


project_report()