import random

# Predefined list of words
words = ["python", "hangman", "random", "string", "loops"]

# Hangman ASCII stages
hangman_stages = [
    """
      +---+
          |
          |
          |
         ===
    """,
    """
      +---+
      O   |
          |
          |
         ===
    """,
    """
      +---+
      O   |
      |   |
          |
         ===
    """,
    """
      +---+
      O   |
     /|   |
          |
         ===
    """,
    """
      +---+
      O   |
     /|\\  |
          |
         ===
    """,
    """
      +---+
      O   |
     /|\\  |
     /    |
         ===
    """,
    """
      +---+
      O   |
     /|\\  |
     / \\  |
         ===
    """
]

# Difficulty levels → limit attempts accordingly
difficulty_levels = {"easy": 8, "medium": 6, "hard": 4}

print("🎮 Welcome to Advanced Hangman!")
print("Choose difficulty level: Easy | Medium | Hard")

# Get difficulty choice
while True:
    choice = input("Enter difficulty: ").lower()
    if choice in difficulty_levels:
        max_attempts = difficulty_levels[choice]
        break
    else:
        print("❌ Invalid choice. Please choose Easy, Medium, or Hard.")

# Select a random word
chosen_word = random.choice(words)
word_length = len(chosen_word)
guessed_word = ["_"] * word_length
guessed_letters = []
wrong_guesses = []

attempts_left = max_attempts
hint_used = False

print("\nLet's start the game!")
print("The word has", word_length, "letters.")
print(" ".join(guessed_word))

# Main game loop
while attempts_left > 0 and "_" in guessed_word:
    print(hangman_stages[max_attempts - attempts_left])
    print(f"Attempts left: {attempts_left}")
    print("Guessed letters:", " ".join(guessed_letters) if guessed_letters else "None")

    # Give player an option to ask for a hint
    if not hint_used:
        use_hint = input("Do you want a hint? (y/n): ").lower()
        if use_hint == "y":
            # Reveal one random hidden letter
            hidden_indices = [i for i, letter in enumerate(guessed_word) if letter == "_"]
            if hidden_indices:
                hint_index = random.choice(hidden_indices)
                guessed_word[hint_index] = chosen_word[hint_index]
                guessed_letters.append(chosen_word[hint_index])
                hint_used = True
                print(f"💡 Hint used! The letter '{chosen_word[hint_index]}' has been revealed.")
                print(" ".join(guessed_word))
                continue

    guess = input("\nEnter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Invalid input! Enter a single letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in chosen_word:
        print("✅ Correct guess!")
        for index, letter in enumerate(chosen_word):
            if letter == guess:
                guessed_word[index] = guess
    else:
        attempts_left -= 1
        wrong_guesses.append(guess)
        print(f"❌ Wrong guess! '{guess}' is not in the word.")
        print(f"Wrong guesses so far: {', '.join(wrong_guesses)}")

    # Show progress
    print(" ".join(guessed_word))

# Game result
if "_" not in guessed_word:
    print("\n🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print(hangman_stages[-1])
    print("\n😞 Game Over! The word was:", chosen_word)
