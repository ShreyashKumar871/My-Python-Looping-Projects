# Prompts the user for a positive integer until they enter one
while True:
    try:
        age = int(input("Enter your age (positive integer): "))
        if age > 0:
            break  # Exit the loop if input is valid
        else:
            print("Please enter a positive number.")
    except ValueError:
        print("Invalid input. Please enter an integer.")
print("Your age is:", age)
