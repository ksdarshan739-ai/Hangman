import random

# Predefined list of 5 words
WORDS = ["python", "hangman", "program", "keyboard", "computer"]
MAX_WRONG = 6


def display_word(word, guessed):
    """Return the word with unguessed letters hidden, e.g. 'p _ t _ _ n'."""
    result = ""
    for letter in word:
        if letter in guessed:
            result += letter + " "
        else:
            result += "_ "
    return result.strip()


def play():
    word = random.choice(WORDS)
    guessed = []          # all letters guessed so far
    wrong_guesses = 0

    print("=== Welcome to Hangman! ===")
    print(f"Guess the word. You can make up to {MAX_WRONG} incorrect guesses.\n")

    while wrong_guesses < MAX_WRONG:
        print("Word:", display_word(word, guessed))
        print(f"Wrong guesses left: {MAX_WRONG - wrong_guesses}")
        print("Guessed letters:", " ".join(guessed) if guessed else "none")

        guess = input("Enter a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue
        if guess in guessed:
            print("You already guessed that letter.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print("Good guess!\n")
        else:
            wrong_guesses += 1
            print("Wrong guess!\n")

        # Win check: every letter of the word has been guessed
        if all(letter in guessed for letter in word):
            print("Word:", display_word(word, guessed))
            print(f"Congratulations, you won! The word was '{word}'.")
            return

    print(f"Game over! You ran out of guesses. The word was '{word}'.")


if __name__ == "__main__":
    play()
    while input("\nPlay again? (y/n): ").lower().strip() == "y":
        print()
        play()
    print("Thanks for playing!")
