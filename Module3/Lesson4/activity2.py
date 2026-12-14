try:
    num1 = 0
    num2 = 0
    num1, num2 = map(int, input("Enter two numbers separated by a comma: ").split(','))
    result = num1 / num2
    print(f"The result after dividing the two numbers {num1} and {num2} is: {result}")
except ZeroDivisionError:
    print("Division by zero is error!!")
except SyntaxError:
    print("The correct formation is '1,2'.")
except ValueError:
    print("Invalid input. Please enter valid integers.")
else:
    print ("No exceptions.")
finally:
    print ("This will execute no matter what.")