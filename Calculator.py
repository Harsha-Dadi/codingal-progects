valid=False
while not valid:

    try:
        bill=float(input("Bill amount:"))
        discount=float(input("Discount amount:"))
        people=int(input("Number of people:"))


        discount_amount=bill*discount/100
        final_bill=bill-discount_amount
        each=final_bill/people
    except ValueError:
        print("Must write in number form only!")
    except ZeroDivisionError:
        print("There cannot be 0 people")
    else:
        print("Final Bill:",final_bill)
        print("Each person pays:",each)

        valid=True
    finally:
        print("Attempt finished.")