import random
import os

WORDS = {
    "python": "Programming Language",
    "backend": "Server-side Development",
    "database": "Stores Data",
    "server": "Handles Client Requests",
    "network": "Connects Computers"
}

STAGES = [
"",
"  O",
"  O\n  |",
"  O\n /|",
"  O\n /|\\",
"  O\n /|\\\n /",
"  O\n /|\\\n / \\"
]

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def draw(word, guessed, hint, wrong):
    clear()
    print("=" * 50)
    print("                 HANGMAN")
    print("=" * 50)

    print(f"Hint   : {hint}")
    print(f"Lives  : {6 - wrong}")
    print(f"Wrong  : {wrong}/6")
    print()

    print(STAGES[wrong])
    print()

    print("Word   :", " ".join(c if c in guessed else "_" for c in word))
    print("Used   :", " ".join(sorted(guessed)) if guessed else "-")
    print("-" * 50)

def play():
    word, hint = random.choice(list(WORDS.items()))
    guessed = set()
    wrong = 0

    while wrong < 6:
        draw(word, guessed, hint, wrong)

        if all(c in guessed for c in word):
            print("\n🎉 You guessed the word:", word.upper())
            return

        guess = input("Guess a letter (or 'quit'): ").lower().strip()

        if guess == "quit":
            return

        if len(guess) != 1 or not guess.isalpha() or guess in guessed:
            continue

        guessed.add(guess)

        if guess not in word:
            wrong += 1

    draw(word, guessed, hint, wrong)
    print("\n💀 Game Over!")
    print("Word was:", word.upper())

def main():
    while True:
        clear()
        print("=" * 50)
        print("           HANGMAN GAME")
        print("=" * 50)
        print("1. Play")
        print("2. Exit")
        print("=" * 50)

        choice = input("Choice: ").strip()

        if choice == "1":
            play()
            if input("\nPlay again? (y/n): ").lower() != "y":
                break
        elif choice == "2":
            break

if __name__ == "__main__":
    main()
