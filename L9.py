# (Create a file named 'data.txt' with some lines of text)
try:
    with open("data.txt", "r") as f:
        for line in f:
            print(line.strip()) # Remove leading/trailing whitespace
except FileNotFoundError:
    print("File not found.")
