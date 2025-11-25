import random

# Predefined word list
words = ["python", "hangman", "coding", "program", "alpha"]

def hangman():
    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("🎮 Welcome to Hangman!")
    print("_ " * len(word))

    while attempts > 0:
        guess = input("\nEnter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single alphabet!")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✔ Good guess!")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts}")

        # Display current progress
        progress = ""
        for letter in word:
            if letter in guessed_letters:
                progress += letter + " "
            else:
                progress += "_ "
        print(progress)

        # Win check
        if "_" not in progress:
            print("\n🎉 Congratulations! You guessed the word!")
            break

    # Lose check
    if attempts == 0:
        print("\n💀 Game Over! The word was:", word)

# Run game
hangman()
