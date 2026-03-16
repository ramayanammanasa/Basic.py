import random
def guessing_game():
    secret_number = random.randint(1, 100)
    guess = None

    print("Welcome to the Guessing Game!")
    print("I'm thinking of a number between 1 and 100. Try to guess it!")
    while guess != secret_number:
        guess = int(input("Enter your guess: "))
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
         print("Too high!")
        else:
            print(f"Congratulations! You guessed the correct number: {secret_number}")
guessing_game()

        