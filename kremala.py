import random
from english_words import get_english_words_set

# Φορτώνουμε το αγγλικό λεξικό
words_set = get_english_words_set(['web2'], lower=True)
words = list(words_set)

# Επιλογή τυχαίας λέξης
secret_word = random.choice(words)
display = ["_"] * len(secret_word)

lives = 6 
guessed_letters = [] 

print("Welcome to Python Hangman!")
print(f"The word has {len(secret_word)} letters: {' '.join(display)}")

while "_" in display and lives > 0:
    guess = input("\nGuess a letter: ").lower()

    # Έλεγχος αν το γράμμα έχει ξαναειπωθεί
    if guess in guessed_letters:
        print(f"You've already guessed the letter '{guess}'!")
        continue
    
    guessed_letters.append(guess)

    # Έλεγχος αν το γράμμα υπάρχει στη λέξη
    if guess in secret_word:
        print(f"Correct! '{guess}' is in the word.")
        
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                display[index] = guess
    else:
        lives -= 1
        print(f"Wrong! '{guess}' is not there. You have {lives} lives left.")

    print(" ".join(display))

# Τέλος παιχνιδιού
if "_" not in display:
    print("\nCongratulations! You found the word:", secret_word)
else:
    print("\nYou lost! The word was:", secret_word)