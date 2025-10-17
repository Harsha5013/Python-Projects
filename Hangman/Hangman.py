import random
from words import words
import string

def get_valid_word(words):
    word = random.choice(words)
    while '-' in word or ' ' in word:
        word = random.choice(words)
    return word.upper()

def hangman():
    word = get_valid_word(words)
    word_letters = set(word)
    alphabet = set(string.ascii_uppercase)
    used_letters = set()

    while len(word_letters) > 0:
        print("\nYou have used these letters:", " ".join(sorted(used_letters)))
        word_list = [letter if letter in used_letters else '_' for letter in word]
        print("Current word:", " ".join(word_list))

        user_letter = input("Guess a letter: ").upper()

        if user_letter in alphabet - used_letters:
            used_letters.add(user_letter)
            if user_letter in word_letters:
                word_letters.remove(user_letter)
                print("✅ Good guess!")
            else:
                print("❌ Wrong guess.")
        elif user_letter in used_letters:
            print("⚠️ You already guessed that letter. Try a new one.")
        else:
            print("🚫 Invalid input. Please enter an alphabet letter.")

    print(f"\n🎉 Congratulations! You guessed the word: {word}")

hangman()
