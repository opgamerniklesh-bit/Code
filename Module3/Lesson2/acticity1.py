def total_calc (bill, tip_per):
    total = bill * (1 + (tip_per / 100))
    total = round(total, 2)
    print (f"Please pay ${total} for your meal.")

bill = float(input("Enter the bill amount: "))
tip_per = float(input("Enter the tip percentage: "))

total_calc(bill, tip_per)