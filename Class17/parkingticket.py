def calculate_change(paid,price):
    change=paid-price
    return change

ticket_price=30
print("Parking ticket machine")
print(f"The parking ticket cost {ticket_price} units.")
print("Accepted coins : 1,5,10,25\n")

coins_inserted=0
total_inserted=0
while True:
    coins=int(input("Insert a coin (1,5,10,25):"))

    if coins!=1 and coins!=5 and coins!=10 and coins!=25:
        continue

    total_inserted+=coins
    coins_inserted+=1
    
    print(f"Inserted{coins}.Total so far: {total_inserted}\n")
    if total_inserted >= ticket_price:
        print("Enough Money inserted")
        break
change_due=calculate_change(total_inserted,ticket_price)
print("Dispensing the ticket")

if change_due == 0:
    pass
else:
    print(f"This is your change:{change_due}units")

print("PARKING TICKET SUMMARY")
print("ticket price:",ticket_price)
print("Coins inserted:",coins_inserted)
print("Total Paid:",total_inserted)
print("Change given:",change_due)
print("Thanks for purchasing your parking ticket")