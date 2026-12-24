import random

words = ["rose", "flower", "colour", "red"]

secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6
won = False

print("Welcome to Hangman Game!")

while wrong_guesses < max_wrong_guesses and not won:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses)

    if all(letter in guessed_letters for letter in secret_word):
        won = True
        print("Congratulations! You won!")

    else:
        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("Already guessed!")

        elif guess in secret_word:
            print("Correct guess!")
            guessed_letters.append(guess)

        else:
            print("Wrong guess!")
            guessed_letters.append(guess)
            wrong_guesses += 1

if not won:
    print("Game Over!")
    print("The word was:", secret_word)