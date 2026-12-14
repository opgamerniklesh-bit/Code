try:
    num = int(input("Enter your age: "))
    print(f"You entered age: {num}")
except ValueError:
    print("Invalid input. Please type a number.")