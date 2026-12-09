id1 = int(input("Enter your employee id: "))

for id1 in range(1,51):
    if id1==37:
        print(f"Critical condition")
        break
    elif id1==20:
        print(f"Employee Id :{id1}")
    elif id1%5==0:
        continue
    elif id1>=51:
        print("Invalid Id")
    