try:
    num1=int(input("Enter number 1:"))
    num2=int(input("Enter number 2:"))
    div=num1/num2
    print("the division is:",div)

except ZeroDivisionError:
    print("Division by zero is an error")
except ValueError:
    print("There is a Value Error!")
except:
    print("Wrong input")

else:
    print("No Exception")
finally:
    print("Code will run") 