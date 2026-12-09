employee_skills = ["Python", "SQL" , "Snowflake" , "Azure" , "AWS" , "Hadoop"]

while True:
    print("Employee Skill Management")
    print("1. Display Skills")
    print("2. Add Skill")
    print("3. Insert Skill")
    print("4. Update Skill")
    print("5. Remove Skill")
    print("6. Search Skill")
    print("7. Count Skills")
    print("8. Sort Skills")
    print("9. Reverse Skills")
    print("10. Copy Skills")
    print("11. Clear Skills")
    print("12. Exit")

    choice = int(input("Enter your choice : "))

    # Display skills
    if choice == 1:
        for skill in employee_skills:
          print(f"Display Skill : {skill}")

    # Add skill
    elif choice == 2:
        skill = str(input("Enter the addition skill : "))
        employee_skills.append(skill)
        print("Skill Added Successfully")

    #insert skill
    elif choice == 3:
        position = int(input("Enter position : "))
        skill = str(input("Insert the skill : "))
        employee_skills.insert(position-1, skill)
        print("Skill inserted Sucesssfully")

    #update skill
    elif choice == 4:
        old_skill = str(input("Enter old skill : "))
        new_skill = str(input("Enter new skill : "))
        employee_skills.update()

