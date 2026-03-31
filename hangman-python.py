import random
# Word categories based on difficulty
easy_words = ["cat", "dog", "sun", "pen"]
medium_words = ["apple", "house", "tiger", "plant"]
hard_words = ["python", "program", "developer", "hangman"]
def choose_word(level):
    if level == 1:
        return random.choice(easy_words)
    elif level == 2:
        return random.choice(medium_words)
    else:
        return random.choice(hard_words)
def hangman():
    print("🎮 Welcome to Hangman Game")
    # Difficulty selection
    print("\nSelect Difficulty Level:")
    print("1. Easy\n2. Medium\n3. Hard")
    level = int(input("Enter choice (1/2/3): "))
    word = choose_word(level)
    word_letters = set(word)
    guessed_letters = set()
    lives = 6
    score = 0
    hint_used = False
    
    print("\nGame Started!")
    while len(word_letters) > 0 and lives > 0:
        print("\nLives:", lives, " | Score:", score)
        print("Guessed letters:", " ".join(guessed_letters))
        # Display word
        display_word = [letter if letter in guessed_letters else "_" for letter in word]
        print("Word:", " ".join(display_word))
        choice = input("\nEnter letter or type 'hint': ").lower()
        # Hint system
        if choice == "hint":
            if not hint_used:
                hint_letter = random.choice(list(word_letters))
                print("💡 Hint: One letter is ->", hint_letter)
                hint_used = True
                score -= 2
            else:
                print("⚠️ Hint already used!")
            continue
        if choice in guessed_letters:
            print("⚠️ Already guessed!")
        elif choice in word_letters:
            guessed_letters.add(choice)
            word_letters.remove(choice)
            score += 5
            print("✅ Correct!")
        else:
            guessed_letters.add(choice)
            lives -= 1
            score -= 1
            print("❌ Wrong!")
    # Result
    if lives == 0:
        print("\n💀 You lost! The word was:", word)
    else:
        print("\n🎉 You won! The word is:", word)
        print("Final Score:", score)
# Run game
hangman()
