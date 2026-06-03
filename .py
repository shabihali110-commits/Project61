bill_amount = float(input("Enter bill amount: "))
paid_amount = float(input("Enter paid amount: "))

due_amount = bill_amount - paid_amount

if due_amount > 0:
    print("Due amount =", due_amount)
elif due_amount == 0:
    print("No due amount. Bill is fully paid.")
else:
    print("Extra amount paid =", abs(due_amount))