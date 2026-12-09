# fruits = ["Apple" , "Mango" , "Banana" , "Lichi" , "Guava"]
# print(fruits[1:1])
# print(fruits[:2])
# print(fruits[3:])
# print(fruits[-1:])
# print(fruits[-1:-5:-2])


numbers = [10,20,30,40,50,10,10]
print(numbers[::2])
numbers.pop()
print(numbers)
numbers.remove(20)
print(numbers)
print(numbers.index(10))
print(numbers.count(10))
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

print(len(numbers))

print(min(numbers))

print(max(numbers))

print(sum(numbers))

# do not modify original list
print(sorted(numbers))