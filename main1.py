import random 
n = random.randint(1, 50)
g = 5
print("Guess the number between 1 and 50")
print(f"You have {g} guesses left.")
while g > 0:
    guess = int(input("Enter your guess: "))
    g -= 1
    if guess < n:
        print("hot!your number is low try again.")
    elif guess > n:
        print("cold!your number is high try again.")
    else:
        print("Congratulations! You've guessed the number!")
        break
else:
    print(f"Sorry, you're out of guesses. The number was {n}.")