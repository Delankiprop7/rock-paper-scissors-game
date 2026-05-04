import random

# Step 1: Generate a random word
word_list = ["apple", "banana", "grape", "orange", "mango"]
word = random.choice(word_list)

# Step 2: Create blanks
display = ["_"] * len(word)

lives = 6
guessed_letters = []

print("Welcome to the Guessing Game!")
print(" ".join(display))

# Game loop
while True:
    # Step 3: Ask user to guess a letter
    guess = input("Guess a letter: ").lower().strip()

    # Prevent repeating guesses
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Step 4: Check if letter is in word
    if guess in word:
        print("Correct guess!")

        # Replace blanks with the guessed letter
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        print("Wrong guess!")
        lives -= 1
        print(f"Lives left: {lives}")

    print(" ".join(display))

    # Step 5: Check if all blanks are filled
    if "_" not in display:
        print("🎉 You win!")
        break

    # Step 6: Check if lives are finished
    if lives == 0:
        print("💀 Game Over!")
        print(f"The word was: {word}")
        break