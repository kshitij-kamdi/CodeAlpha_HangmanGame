import random

# Hangman stages visualization
hangman_stages = [
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   \\|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   \\|/
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   \\|/
       |    |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   \\|/
       |    |
       |   / \\
    --------
    """
]

# List of predefined words
words = ["python", "hangman", "computer", "programming", "keyboard"]

def play_hangman():
    """Main function to play Hangman game"""
    
    # Select a random word
    secret_word = random.choice(words).lower()
    word_length = len(secret_word)
    
    # Initialize game variables
    guessed_letters = []
    correct_guesses = []
    incorrect_guesses = []
    max_incorrect = 6
    
    print("=" * 50)
    print("WELCOME TO HANGMAN!")
    print("=" * 50)
    print(f"\nThe word has {word_length} letters.")
    print("\nYou have 6 incorrect guesses allowed.\n")
    
    # Main game loop
    while True:
        # Display current hangman stage
        print(hangman_stages[len(incorrect_guesses)])
        
        # Display word progress
        display_word = ""
        for letter in secret_word:
            if letter in correct_guesses:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("Word: " + display_word)
        
        # Display game status
        print(f"\nCorrect guesses: {len(correct_guesses)}")
        print(f"Incorrect guesses: {len(incorrect_guesses)}/{max_incorrect}")
        
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        
        # Check if player has won
        if all(letter in correct_guesses for letter in secret_word):
            print("\n" + "=" * 50)
            print(f"🎉 CONGRATULATIONS! You won!")
            print(f"The word was: {secret_word}")
            print("=" * 50)
            break
        
        # Check if player has lost
        if len(incorrect_guesses) >= max_incorrect:
            print(hangman_stages[len(incorrect_guesses)])
            print("\n" + "=" * 50)
            print("💀 GAME OVER! You lost!")
            print(f"The word was: {secret_word}")
            print("=" * 50)
            break
        
        # Get player input
        while True:
            guess = input("\nGuess a letter: ").lower()
            
            # Validate input
            if len(guess) != 1:
                print("Please enter only one letter!")
                continue
            
            if not guess.isalpha():
                print("Please enter a valid letter (a-z)!")
                continue
            
            if guess in guessed_letters:
                print("You've already guessed that letter!")
                continue
            
            break
        
        # Process the guess
        guessed_letters.append(guess)
        
        if guess in secret_word:
            correct_guesses.append(guess)
            print(f"✓ Good guess! '{guess}' is in the word!")
        else:
            incorrect_guesses.append(guess)
            print(f"✗ Sorry! '{guess}' is not in the word.")
        
        print()

def main():
    """Entry point of the game"""
    while True:
        play_hangman()
        
        # Ask if player wants to play again
        while True:
            play_again = input("\nDo you want to play again? (yes/no): ").lower()
            if play_again in ['yes', 'y']:
                print("\n" * 2)
                break
            elif play_again in ['no', 'n']:
                print("\nThanks for playing Hangman! Goodbye!")
                return
            else:
                print("Please enter 'yes' or 'no'!")

if __name__ == "__main__":
    main()
