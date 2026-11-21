def greet_customer():
    print("Welcome to the lemonade stand ")
    print("Fresh lemonade made just for you ")

greet_customer()

price_per_cup=float(input("Enter the price per cup($)"))
cups_sold=int(input("Enter the cups sold"))

def calculate_total(price,cups):
    total=price*cups
    return total

total_cost=calculate_total(price_per_cup,cups_sold)
rounded_total=round(total_cost,2)
print("total cost",rounded_total)

amount_paid=float(input("Enter the amount paid by the user:"))

def calculate_change(paid,total):
    change=paid-total
    return change

change_due=calculate_change(amount_paid,rounded_total)
rounded_change=round(change_due,2)

print("The change is:",rounded_change)