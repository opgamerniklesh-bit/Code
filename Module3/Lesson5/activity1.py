import random
playing = True
number = random.randint(1, 9)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 9.")
print("You have unlimited attempts to guess the number!")
print("Let's begin!")

while playing == True:
    guess = int(input("Enter your guess: "))
    if number == guess:
        print("Congratulations! You guessed the number correctly!")
        break
    else:
        print("Sorry, that's not the correct number! Try again.")
        continue