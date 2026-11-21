def greet_customer():
    print("Welcome to the Art supply store ")
    print("A lot of art supplys are here to purchase ")

greet_customer()

price_per_supply=float(input("Enter the price per art supply($):"))
supplys_sold=int(input("Enter the Art supplys sold:"))

def calculate_total(price,supplys):
    total=price*supplys
    return total

total_cost=calculate_total(price_per_supply,supplys_sold)
rounded_total=round(total_cost,2)
print("total cost",rounded_total)

amount_paid=float(input("Enter the amount paid by the customer:"))

def calculate_change(paid,total):
    change=paid-total
    return change

change_due=calculate_change(amount_paid,rounded_total)
rounded_change=round(change_due,2)

def thank_you_msg(items):
    if items >= 5:
        return"Great choices,You picked many art supplys"
    else:
        return"Thanks for shopping at the art supplies store!"

closing_msg=thank_you_msg(supplys_sold)    
print("ART SUPPLY BILL")
print("Price per supply:",price_per_supply)
print("Supplys bought:",supplys_sold)
print("Total cost:",rounded_total)
print("Amount paid:",amount_paid)
print("The change is:",rounded_change)
print(closing_msg)