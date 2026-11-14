print("guessing game")
number=27
max_guesses=5
count=0
guess=0
while count < max_guesses and guess != number:
    guess=int(input("Your Guess:"))
    count=count+1
    if guess == number:
        print("What a lucky guess,it was 27 as you guessed in",count," attempts")

    else:
        if guess > number:
            diff=guess-number
        else:
            diff=number-guess
        if diff >=20:
            print("Ice cold!,you are far away from the number")

        elif diff >= 10:
            print("Cold.But Mildly far away")
        elif diff >= 5:
            print("Warm.Getting close")
        else:
            print("Hot!.Very close You almost got it")

        remainings=max_guesses-count
        if remainings > 0:
            print("Lives remaining:",end="")
            for i in range(remainings):
                print("*",end="")
            print()
            print()

if guess != number:
    print("="* 42)
    print("GAMEOVER, you used all 5 attempts")
    print("the secret number was",number)
    print("="*42)



