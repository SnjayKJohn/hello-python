print("Hello, World!")
print("*" * 15)
text = "This is a sample application."
text = text.upper()
print(text)
print(type(text))
print(type(42))
print(type(range(5)))

# conditional statements
temparature = 20
if temparature > 30:
    print("It's a hot day.")
    print("Stay hydrated!")
elif temparature < 10:
    print("It's a cold day.")
    print("Wear a jacket!")
elif temparature < 20 and temparature >= 10:
    print("It's a bit chilly.")
else:
    print("It's a moderate day.")


age = 25
message = "Eligible to vote." if age >= 18 else "Not eligible to vote."
print(message)

message = "Senior Citizen." if age >= 65 else "Adult." if 65 > age >= 18 else "Minor."
print(message)

# loops
for i in range(10):
    print(f"Iteration X {i+1}", (i+1) * "*")
    if i == 5:
        print("Successfully exited the loop.")
        break

for i in range(1, 6, 2):
    print(f"Iteration Y {i}", (i) * "*")
else:
    print("Loop completed without break.")

for char in "Python":
    print(char)

for x in range(3):
    for y in range(2):
        print(f"X: {x}, Y: {y}")

for x in ["apple", "banana", "cherry"]:
    print(x)

number = 12
while number > 0:
    print(f"Number is {number}")
    number //= 3  # number = number // 3 (divide by 3 and floor the result  )

# command = ""
# while command.lower() != "exit":
#     command = input("Enter 'exit' to quit: ")
#     print(f"You entered: {command}")

# functions


def greet(first_name, last_name="Doe"):
    return f"Hello, {first_name} {last_name}!"


print(greet("Alice"))
print(greet("Bob", "Smith"))

# function to add two numbers


def add(a, b):
    return a + b


print(f"Sum: {add(5, 7)}")
print(f"Sum: {add(b = 10, a = 15)}")


def print_numbers(*numbers):
    print("Numbers:", numbers)


print_numbers(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
