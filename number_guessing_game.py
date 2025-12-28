import random

print(" Welcome to the Number Guessing Game ")

while True:
    # Difficulty selection
    print("\nChoose Difficulty Level:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")

    choice = int(input("Enter your choice (1/2/3): "))

    if choice == 1:
        secret_number = random.randint(1, 50)
        max_attempts = 10
    elif choice == 2:
        secret_number = random.randint(1, 100)
        max_attempts = 7
    elif choice == 3:
        secret_number = random.randint(1, 200)
        max_attempts = 5
    else:
        print("Invalid choice! Defaulting to Medium.")
        secret_number = random.randint(1, 100)
        max_attempts = 7

    attempts = 0

    # Game loop
    while attempts < max_attempts:
        guess = int(input("\nEnter your guess: "))
        attempts += 1

        if guess > secret_number:
            print("Too high")
        elif guess < secret_number:
            print("Too low")
        else:
            print(f" Correct! You guessed it in {attempts} attempts.")
            break

    # If attempts finished and number not guessed
    if attempts == max_attempts and guess != secret_number:
        print(f"\n Out of attempts! The number was {secret_number}")

    # Replay option
    play_again = input("\nDo you want to play again? (y/n): ").lower()
    if play_again != 'y':
        print(" Thanks for playing! Goodbye.")
        break

    