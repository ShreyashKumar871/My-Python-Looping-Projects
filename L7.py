numbers = [1, 2, 3, 4, 5, 6]
even_numbers = []
for number in numbers:
    if number % 2 == 0: # Check if the number is even
        even_numbers.append(number)
print("Even numbers:", even_numbers)
