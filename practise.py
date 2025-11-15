# --------------------------
# #1 — Variables & Printing
# --------------------------

name = "Sam"          # change to your name
age = 15              # change to your age
favorite_color = "blue"   # change to your favorite color

print(f"My name is {name}, I am {age} years old, and my favorite color is {favorite_color}.\n")


# --------------------------
# #2 — Simple Math
# --------------------------

a = 8
b = 2

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Quotient:", a / b, "\n")


# --------------------------
# #3 — If / Else
# --------------------------

num = int(input("Enter a number: "))

if num > 0:
    print("Positive\n")
elif num < 0:
    print("Negative\n")
else:
    print("Zero\n")


# --------------------------
# #4 — Loops
# --------------------------

print("Numbers from 1 to 20:")
for i in range(1, 21):
    print(i)
print()


# --------------------------
# #5 — Functions
# --------------------------

def greet(name):
    print("Hello,", name + "!")

greet("Sam")      # change the name here
