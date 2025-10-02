import random

magic = random.randint(1,10)
ans = int(input("Guess a number between 1 and 10: "))
while ans != magic:
    if ans > magic:
        print("The number is too high")
    elif ans < magic:
        print("The number is too low")
        ans = int(input("Guess a number between 1 and 100: "))
else:
    print("You guessed the number     ")
