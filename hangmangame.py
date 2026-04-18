import random

# 1. Setup: A list of 5 words
words = ["apple", "pizza", "smart", "cloud", "music"]

# 2. Initialization
target_word = random.choice(words)
display = ["_"] * len(target_word)  # Creates a list of underscores
lives = 6

print("Welcome to Hangman!")

# 3. The Game Loop
while lives > 0 and "_" in display:
    print("\nWord: " + " ".join(display))
    print(f"Lives remaining: {lives}")
    
    guess = input("Guess a letter: ").lower()

    # 4. Logic: Check if the guessed letter is in the word
    if guess in target_word:
        # Update the underscores with the correct letter
        for i in range(len(target_word)):
            if target_word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        # Penalty for wrong guess
        lives = lives - 1
        print("Wrong guess!")

# 5. Ending the game
if "_" not in display:
    print("\nCongratulations! You won! The word was: " + target_word)
else:
    print("\nGame Over! You ran out of lives. The word was: " + target_word)