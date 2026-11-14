print("guessing game")
number=27
guess=int(input("Write a number between 1-50"))
if guess <=50 and guess >=0:
    print("Nice guess,Hint:",50-27)
elif guess==27:
    print("Amazing you guessed the number")
else:
    print("Make another guess")