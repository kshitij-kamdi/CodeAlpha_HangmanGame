# Hangman Game 🎮

A fun command-line implementation of the classic Hangman word-guessing game written in Python.

## Overview

In this game, the computer randomly selects a word from a predefined list, and your goal is to guess the word letter by letter before the hangman drawing is completed. You have 6 incorrect guesses allowed before the game ends.

## Features

- 🎯 **Interactive Gameplay**: Guess letters one at a time to reveal the hidden word
- 🎨 **Visual Hangman Stages**: ASCII art visualization of the hangman as you make incorrect guesses
- ✅ **Input Validation**: Ensures only valid single letter inputs are accepted
- 📊 **Game Statistics**: Tracks correct and incorrect guesses throughout the game
- 🔄 **Replay Option**: Play multiple rounds without restarting the program
- 🎪 **User-Friendly**: Clear, colorful game interface with helpful feedback

## Requirements

- Python 3.x

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. No additional dependencies are required

## How to Play

1. Run the game:
   ```bash
   python hangman_game.py
   ```

2. The game will display:
   - The current hangman stage
   - The word progress (blanks for unguessed letters)
   - Your correct and incorrect guesses
   - The number of incorrect guesses remaining

3. Guess one letter at a time when prompted

4. Win by guessing all letters before reaching 6 incorrect guesses

5. After each game, you can choose to play again or quit

## Game Rules

- You get **6 incorrect guesses** before losing
- Each guess must be a **single letter (a-z)**
- You cannot guess the **same letter twice**
- **Correct guesses** reveal all instances of that letter in the word
- **Incorrect guesses** add a body part to the hangman drawing
- The game ends when you either:
  - Guess the entire word → **You Win!** 🎉
  - Reach 6 incorrect guesses → **Game Over** 💀

## Word List

The game currently includes the following words:
- python
- hangman
- computer
- programming
- keyboard

To add more words, simply edit the `words` list in `hangman_game.py`:

```python
words = ["python", "hangman", "computer", "programming", "keyboard", "your_word_here"]
```

## Example Gameplay

```
==================================================
WELCOME TO HANGMAN!
==================================================

The word has 6 letters.

You have 6 incorrect guesses allowed.

       ------
       |    |
       |
       |
       |
       |
    --------

Word: _ _ _ _ _ _ 

Correct guesses: 0
Incorrect guesses: 0/6

Guess a letter: e
✓ Good guess! 'e' is in the word!
```

## Future Enhancements

- Add difficulty levels (Easy, Medium, Hard)
- Expand word categories (Animals, Movies, Countries, etc.)
- Add word hints
- Track statistics across games
- Implement scoring system

## License

This project is open-source and available for personal and educational use.

## Author

Created as a fun Python learning project!

---

**Enjoy the game and happy guessing!** 🎲
