
import random

HANGMAN_PICS = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

WORDS = {
    "easy": ["cat", "dog", "sun", "book", "tree"],
    "medium": ["python", "laptop", "hangman", "college", "science"],
    "hard": ["algorithm", "artificial", "complexity", "visualization"]
}


def choose_word():
    while True:
        level = input("Choose difficulty (easy / medium / hard): ").lower()
        if level in WORDS:
            return random.choice(WORDS[level]), level
        else:
            print("❌ Invalid difficulty.")


def play_game():
    word, level = choose_word()
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = len(HANGMAN_PICS) - 1

    hint_used = False

    print("\n🎯 Difficulty:", level.capitalize())
    print("🪢 Hangman Game Started!")

    while wrong_guesses < max_wrong:
        print(HANGMAN_PICS[wrong_guesses])

        display_word = " ".join(
            [letter if letter in guessed_letters else "_" for letter in word]
        )
        print("Word:", display_word)
        print("Guessed letters:", " ".join(sorted(guessed_letters)))

        if "_" not in display_word:
            print("\n🎉 You WON! The word was:", word)
            return

        choice = input("\nGuess a letter (or type 'hint'): ").lower()

        if choice == "hint":
            if hint_used:
                print("⚠️ Hint already used!")
                continue
            hint_letter = random.choice([l for l in word if l not in guessed_letters])
            guessed_letters.add(hint_letter)
            hint_used = True
            print("💡 Hint revealed letter:", hint_letter)
            continue

        if len(choice) != 1 or not choice.isalpha():
            print("❌ Enter a single alphabet only.")
            continue

        if choice in guessed_letters:
            print("⚠️ Letter already guessed.")
            continue

        guessed_letters.add(choice)

        if choice not in word:
            wrong_guesses += 1
            print("❌ Wrong guess!")
        else:
            print("✅ Correct guess!")

    print(HANGMAN_PICS[wrong_guesses])
    print("\n💀 Game Over!")
    print("The word was:", word)


def main():
    print("🔥 ADVANCED HANGMAN 🔥")

    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("👋 Thanks for playing!")
            break


main()