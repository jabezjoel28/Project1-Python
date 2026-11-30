import random

WORDS = ["PYTHON", "COMPUTER", "PROGRAM", "KEYBOARD", "DEVELOPER"]
MAX_WRONG_GUESSES = 6


def display_word(word, guessed_letters):
    """Return the word with unguessed letters hidden."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_hangman():
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("\n===== HANGMAN GAME =====")
    print("Guess the hidden word one letter at a time.")
    print(f"You have {MAX_WRONG_GUESSES} incorrect guesses available.")

    while wrong_guesses < MAX_WRONG_GUESSES:
        print("\nWord:", display_word(word, guessed_letters))
        print(f"Incorrect guesses: {wrong_guesses}/{MAX_WRONG_GUESSES}")
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) or "None")

        guess = input("Enter one letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetic letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("Correct! The letter is in the word.")
            if all(letter in guessed_letters for letter in word):
                print(f"\nCongratulations! You guessed the word: {word}")
                return
        else:
            wrong_guesses += 1
            print("Sorry, that letter is not in the word.")

    print(f"\nGame over! The word was: {word}")


if __name__ == "__main__":
    while True:
        play_hangman()
        again = input("\nWould you like to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
