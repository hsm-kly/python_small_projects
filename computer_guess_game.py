import random


def introduce_game():
    print("Think of a number between 1 and 1000 (inclusive).")
    print("I will try to guess it!")
    print("After each guess, respond with:")
    print("'higher' if my guess is lower than your number.")
    print("'lower' if my guess is higher than your number.")
    print("'correct' if my guess is correct.")

def get_feedback(guess):
    while True:
        feedback = input(f"My guess is {guess}. Is it 'higher', 'lower', or 'correct'? ").strip().lower()
        if feedback in ['higher', 'lower', 'correct']:
            return feedback
        else:
            print("Invalid input. Please respond with 'higher', 'lower', or 'correct'.")


a = 1
b = 1000
guess = random.randint(a, b)
introduce_game()
feedback = get_feedback(guess)
if feedback == 'correct':
    print("Yay! I guessed your number on the first try!")
while feedback != 'correct':
    if feedback == 'higher':
        a = guess + 1
    elif feedback == 'lower':
        b = guess - 1
    guess = random.randint(a, b)
    feedback = get_feedback(guess)
print(f"Yay! I guessed your number: {guess}")