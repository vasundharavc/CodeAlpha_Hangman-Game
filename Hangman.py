import random

# List of words
words = ["python", "apple", "mango", "tiger", "chair"]

# Choose random word
secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print(" Welcome to Hangman Game!")

while wrong_guesses < max_wrong:
    # Display word
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("⚠ You already guessed that letter!")
    elif guess in secret_word:
        print("Correct guess!")
        guessed_letters.append(guess)
    else:
        print("Wrong guess!")
        guessed_letters.append(guess)
        wrong_guesses += 1
        print("Remaining chances:", max_wrong - wrong_guesses)

if wrong_guesses == max_wrong:
    print("\n Game Over! The word was:", secret_word)