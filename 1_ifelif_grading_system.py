marks = int(input("Enter your marks :"))

if marks<0:
    print(f"Invalid marks :{marks}")
elif marks>=0 and marks<40:
    print(f"Fail :{marks}")
elif marks>=40 and marks<60:
    print(f"Grade C :{marks}")
elif marks>=60 and marks<70:
    print(f"Grade B :{marks}")
elif marks>=70 and marks<80:
    print(f"Grade A :{marks}")
elif marks>=80 and marks<90:
    print(f"Grade A+ :{marks}")
elif marks>=90 and marks<100:
    print(f"Grade A++ :{marks}")
else:
    print("Error")