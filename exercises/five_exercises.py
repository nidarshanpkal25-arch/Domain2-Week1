
# Five Basic Programming Exercises

# Exercise 1: Add two numbers
a = int(input("First number: "))
b = int(input("Second number: "))
print("Sum:", a + b)

# Exercise 2: Find square
num = int(input("Enter a number: "))
print("Square:", num * num)

# Exercise 3: Check even or odd
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Exercise 4: Find largest of three numbers
a = int(input("First number: "))
b = int(input("Second number: "))
c = int(input("Third number: "))

print("Largest:", max(a, b, c))

# Exercise 5: Calculate factorial
num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial:", factorial)
