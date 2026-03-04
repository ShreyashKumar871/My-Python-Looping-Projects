# Generates the first 10 numbers in the Fibonacci sequence
a, b = 0, 1
fibonacci_sequence = []
while len(fibonacci_sequence) < 10:
    fibonacci_sequence.append(a)
    a, b = b, a + b # Update a and b for the next iteration

print("Fibonacci sequence:", fibonacci_sequence)
