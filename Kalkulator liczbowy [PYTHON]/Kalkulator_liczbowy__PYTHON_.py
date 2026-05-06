print("Numerical calculator")

number_1 = float(input("Enter your first number: "))
number_2 = float(input("Enter your second number: "))

while number_2 == 0:
    print("Division by zero is not allowed. Please enter a non-zero second number.")
    number_2 = float(input("Enter your second number: "))


print("Select one of the following arithmetic operations based on the number assigned to the arithmetic operation: ")
print("1.Addition ")
print("2.Subtraction ")
print("3.Multiplication ")
print("4.Division ")

choice = int(input("Select arithmetic operation (1/2/3/4): "))

if choice == 1:
    sum = number_1 + number_2
    print(f"The result of the addition is: {sum}")
elif choice == 2:
    difference = number_1 - number_2
    print(f"The result of the subtraction is: {difference}")
elif choice == 3:
    product = number_1 * number_2
    print(f"The result of the multiplication is: {product}")
elif choice == 4:
    quotient = number_1 / number_2
    print(f"The result of the division is: {quotient}")
else:
    print("Invalid input")


