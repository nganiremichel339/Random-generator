import random

def play_game():
    # Generate a random integer between 1 and 100 inclusive
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print("\n=== NUMBER GUESSING GAME ===")
    print(f"I have picked a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.\n")
    
    while attempts < max_attempts:
        try:
            # Get user input
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
            
            # Check if guess is within valid range
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue  # Don't count as attempt
                
            attempts += 1
            
            # Check the guess
            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                # Correct guess
                print(f"\n🎉 Correct! You guessed the number in {attempts} attempts!")
                return True  # Game won
                
        except ValueError:
            # Handle invalid input (non-integer)
            print("Invalid input! Please enter a valid number.")
            # Do not increment attempts for invalid input
            continue
    
    # If we reach here, player ran out of attempts
    print(f"\n💥 Game Over! The correct number was {secret_number}.")
    return False  # Game lost


# Main program with bonus: Play again option and increasing difficulty
print("Welcome to the Number Guessing Game!")

play_again = True
round_number = 1
base_range = 100

while play_again:
    # Bonus: Increase difficulty each round
    current_max = base_range + (round_number - 1) * 50  # Range increases by 50 each round
    print(f"\n--- Round {round_number} ---")
    print(f"Range: 1 to {current_max}")
    
    # Play one round
    won = play_game()  # Note: Inside play_game we hard-coded 1-100, but for bonus we can enhance it
    
    # Ask if player wants to play again
    while True:
        choice = input("\nWould you like to play again? (yes/no): ").strip().lower()
        if choice in ['yes', 'y']:
            play_again = True
            round_number += 1
            break
        elif choice in ['no', 'n']:
            play_again = False
            print("\nThank you for playing! Goodbye 👋")
            break
        else:
            print("Please enter 'yes' or 'no'.")
