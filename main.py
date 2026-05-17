"""
hangman.py — A console-based Hangman game in Python.

Rules:
  - Guess the hidden word one letter at a time.
  - You have 6 lives (wrong guesses) before the hangman is complete.
  - Both uppercase and lowercase input are accepted.
"""

import random


# ---------------------------------------------------------------------------
# Word list — easy to expand: just add more entries.
# Each entry includes:
#   - word: the hidden word
#   - category: clue displayed to the player (animal/place/food/object)
#
# No AI required.
# ---------------------------------------------------------------------------
WORD_LIST = [
    {"word": "python",  "category": "animal"},
    {"word": "jungle",  "category": "place"},
    {"word": "planet",  "category": "place"},
    {"word": "castle",  "category": "place"},
    {"word": "garden",  "category": "place"},

    {"word": "rocket",  "category": "place"},
    {"word": "bridge",  "category": "place"},
    {"word": "silver",  "category": "food"},
    {"word": "winter",  "category": "place"},
    {"word": "temple",  "category": "place"},

    {"word": "basket",  "category": "food"},
    {"word": "dragon",  "category": "animal"},
    {"word": "pencil",  "category": "object"},
    {"word": "flight",  "category": "place"},
    {"word": "mirror",  "category": "object"},

    {"word": "bottle",  "category": "object"},
    {"word": "forest",  "category": "place"},
    {"word": "candle",  "category": "object"},
    {"word": "pillow",  "category": "object"},
    {"word": "ladder",  "category": "object"},

    {"word": "camera",  "category": "object"},
    {"word": "diamond", "category": "object"},
    {"word": "blanket", "category": "object"},
    {"word": "chimney", "category": "object"},
    {"word": "thunder", "category": "place"},
]


# ---------------------------------------------------------------------------
# ASCII art for each stage of the hangman (0 = fresh, 6 = game over).
# Each stage adds one body part.
# ---------------------------------------------------------------------------
HANGMAN_STAGES = [
    # Stage 0 — nobody there yet
    """
   +---+
   |   |
       |
       |
       |
       |
===========
    """,
    # Stage 1 — head
    """
   +---+
   |   |
   O   |
       |
       |
       |
===========
    """,
    # Stage 2 — head + body
    """
   +---+
   |   |
   O   |
   |   |
       |
       |
===========
    """,
    # Stage 3 — head + body + left arm
    """
   +---+
   |   |
   O   |
  /|   |
       |
       |
===========
    """,
    # Stage 4 — head + body + both arms
    """
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
===========
    """,
    # Stage 5 — head + body + both arms + left leg
    """
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
===========
    """,
    # Stage 6 — full hangman (game over)
    """
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
===========
    """,
]


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def display_hangman(wrong_count: int) -> None:
    """Print the hangman ASCII art for the given number of wrong guesses."""
    print(HANGMAN_STAGES[wrong_count])


def build_word_display(secret_word: str, guessed_letters: set) -> str:
    """Return a spaced display string for the secret word."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)


def get_valid_guess(guessed_letters: set) -> str:
    """
    Prompt the player for a single alphabetic letter.

    Keeps asking until the player enters:
      - exactly one character
      - that is a letter (a–z)
      - that has not been guessed before

    Returns the letter in lowercase.
    """
    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1:
            print("Please enter exactly ONE letter.\n")
        elif not guess.isalpha():
            print("Please enter an ALPHABETIC character only.\n")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.\n")
        else:
            return guess


# ---------------------------------------------------------------------------
# Core game logic
# ---------------------------------------------------------------------------

def play_game() -> None:
    """Run a single round of Hangman."""

    entry = random.choice(WORD_LIST)
    secret_word = entry["word"]
    category = entry["category"]

    guessed_letters: set = set()  # letters the player has tried
    wrong_guesses: int = 0       # number of incorrect guesses
    max_wrong: int = 6           # lives / maximum wrong guesses allowed

    print("\n" + "=" * 40)
    print("       A new game is starting!")
    print("=" * 40)
    print(f"The word has {len(secret_word)} letters. Good luck!\n")
    print(f"Clue: a {category} word.\n")

    # ---- Main game loop ------------------------------------------------
    while wrong_guesses < max_wrong:

        # Show current hangman drawing
        display_hangman(wrong_guesses)

        # Show current word progress
        word_display = build_word_display(secret_word, guessed_letters)
        print(f"Word:          {word_display}")
        print(f"Attempts left: {max_wrong - wrong_guesses}")

        if guessed_letters:
            tried = ", ".join(sorted(guessed_letters))
            print(f"Letters tried: {tried}")

        print()

        # Get a valid guess from the player
        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        print()  # blank line for breathing room

        # Evaluate the guess
        if guess in secret_word:
            print("✔  Correct!\n")
        else:
            wrong_guesses += 1
            print(f"✘  Wrong! ({max_wrong - wrong_guesses} attempt(s) remaining)\n")

        # Check win condition — every letter has been guessed
        if all(letter in guessed_letters for letter in secret_word):
            display_hangman(wrong_guesses)
            print(f"Word: {secret_word.upper()}\n")
            print("🎉  Congratulations! You guessed the word!\n")
            return

    # ---- Player ran out of attempts ------------------------------------
    display_hangman(wrong_guesses)
    print(f"Game over! The word was: {secret_word.upper()}\n")
    print("Better luck next time!\n")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """Display the welcome message and manage the play-again loop."""

    print("\n" + "#" * 40)
    print("#                                      #")
    print("#        Welcome to Hangman!           #")
    print("#                                      #")
    print("#" * 40)
    print("\nTry to guess the secret word.")
    print("You have 6 wrong guesses before the hangman is complete.\n")

    while True:
        play_game()

        # Ask whether the player wants another round
        while True:
            again = input("Would you like to play again? (y/n): ").strip().lower()
            if again in ("y", "yes"):
                break
            elif again in ("n", "no"):
                print("\nThanks for playing Hangman! See you next time. 👋\n")
                return
            else:
                print("Please enter 'y' for yes or 'n' for no.")


if __name__ == "__main__":
    main()

