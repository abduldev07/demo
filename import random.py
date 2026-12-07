import random


def play_game():
  print("Welcome to the Number Guessing Game!")
  secret_number = random.randint(1, 10)
  guess = int(input("Guess a number between 1 and 10: "))

  if guess == secret_number:
    print("You got it right!")
  else:
    print(f"Wrong! The number was {secret_number}.")


if __name__ == "__main__":
  play_game()

