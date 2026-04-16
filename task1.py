import random

# Predefined words
words = ["apple", "tiger", "chair", "plant", "robot"]

# Random word selection
word = random.choice(words)

# Game setup
guessed_word = ["_"] * len(word)
wrong_guesses = 0
max_wrong = 6
guessed_letters = []

print("🎮 Welcome to Hangman!")

# Game loop
while wrong_guesses < max_wrong and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed letters:", guessed_letters)

    letter = input("Enter a letter: ").lower()

    # Check if already guessed
    if letter in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue

    guessed_letters.append(letter)

    # Check if correct
    if letter in word:
        print("✅ Correct guess!")
        for i in range(len(word)):
            if word[i] == letter:
                guessed_word[i] = letter
    else:
        print("❌ Wrong guess!")
        wrong_guesses += 1

# Result
if "_" not in guessed_word:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n💀 You lost! The word was:", word)
