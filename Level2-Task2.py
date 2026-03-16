import random

def number_guesser():
    lower_bound = int(input("Enter the lower bound of the range: ")) #Lower bound
    upper_bound = int(input("Enter the upper bound of the range: ")) #upper bound
    secret_number = random.randint(lower_bound, upper_bound)
    guess = None

    print(f"Welcome to the Number Guesser Game!")
    print(f"I'm thinking of a number between {lower_bound} and {upper_bound}. Try to guess it!")
    while guess != secret_number:
        guess = int(input("Enter your guess: "))
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Congratulations! You guessed the correct number: {secret_number}")
number_guesser()
print ("hello world")
