a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a < b and a < c:
    min = a
elif b < a and b < c:
    min = b
else:
    min = c

if a > b and a > c:
    max = a
elif b > a and b > c:
    max = b
else:
    max = c

print("Minimum number is:", min)
print("Maximum number is:", max)
