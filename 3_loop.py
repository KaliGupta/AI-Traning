# for i in range(0,10):
#     print(f"Hii {i}")

# for i in range(1,10):
#     print(f"Hello {i}")



# print even no
for i in range(1,50):
    if i%2==0:
       print(f"Even number between 1 and 50 : {i}")

# sum of even no
sum = 0
for i in range(1,50):
    if i%2==0:
        sum = sum + i
print(f"Sum of even no: {sum}")

# count of even no
count=0
for i in range(1,50):
    if i%2==0:
       count+=1
print(f"Count of even no: {count}")

# print odd no
for i in range(1,50):
    if i%2!=0:
       print(f"Odd number between 1 and 50 : {i}")


# sum of odd no
sum1 = 0
for i in range(1,50):
    if i%2!=0:
        sum1 = sum1 + i
print(f"Sum of odd no: {sum1}")

# count of odd no
count1=0
for i in range(1,50):
    if i%2==0:
       count1+=1
print(f"Count of odd no: {count1}")



# sum of all number
sum2 = 0
for i in range(1,50):
        sum2 = sum2 + i
print(f"Sum of all no: {sum2}")


# avg of all number
avg = sum2/50
print(f"Avg of all no: {avg}")

