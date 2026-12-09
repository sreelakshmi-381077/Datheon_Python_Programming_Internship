"""Task 1: Console Hangman word-guessing game."""

import random

WORDS = [
    "PYTHON", "COMPUTER", "NETWORK", "DATABASE", "ALGORITHM",
    "INTERNET", "PROGRAM", "KEYBOARD", "SOFTWARE", "DEVELOPER"
]

HANGMAN_STAGES = [
    r"""
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    ========="""
]


def display_game(secret_word, guessed_letters, wrong_guesses):
    """Display the gallows, masked word, and guessed letters."""
    print(HANGMAN_STAGES[wrong_guesses])
    masked = " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )
    print("\nWord:", masked)
    print("Guessed letters:", " ".join(sorted(guessed_letters)) or "None")
    print(f"Incorrect guesses remaining: {6 - wrong_guesses}")


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("\n===== HANGMAN WORD GUESSING GAME =====")
    print("Guess the hidden word one letter at a time.")
    print("You have 6 incorrect guesses.")

    while wrong_guesses < 6:
        display_game(secret_word, guessed_letters, wrong_guesses)

        guess = input("\nEnter one letter (or type 'quit' to exit): ").strip().upper()

        if guess == "QUIT":
            print("Game ended. The word was:", secret_word)
            return
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter. No attempt is deducted.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
            if all(letter in guessed_letters for letter in secret_word):
                display_game(secret_word, guessed_letters, wrong_guesses)
                print("\nCongratulations! You guessed the word:", secret_word)
                return
        else:
            wrong_guesses += 1
            print("Incorrect guess!")

    display_game(secret_word, guessed_letters, wrong_guesses)
    print("\nGame over! The correct word was:", secret_word)


def main():
    while True:
        play_game()
        again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    main()
