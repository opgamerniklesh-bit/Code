def amount_due (a, b):
    remain = a - b
    print (f"The  amount you get back is: {remain}")

payamount = float(input("Enter the total amount: "))
pay= float(input("Enter the payment amount: "))
amount_due(pay, payamount)