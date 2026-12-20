try:
    var=int(input("Enter a number"))
    print("The number is:",var)
except ValueError as ex:
    print("Wrong input",ex)
