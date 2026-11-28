def total_bill(bill_amount,tip_percentage):
    total=bill_amount*(1+0.01*tip_percentage)
    total=round(total,2)
    print(f"Please pay ${total}")
    return total





total_bill(150,40)

def seating_arrangments(guests):
    """This is a recursive function to find the number of seating arrangmnts for guests."""
    if guests == 0 or guests ==1:
        return 1
    else:
        return guests * seating_arrangments(guests -1)
print(seating_arrangments.__doc__)

print("Seating arrangments for 1 guest:",seating_arrangments(1))
print("seating arrangments for 2 guests:",seating_arrangments(2))
print("seating arrangments for 3 guests:",seating_arrangments(3))
print("seating arrangments for 5 guests:",seating_arrangments(5))