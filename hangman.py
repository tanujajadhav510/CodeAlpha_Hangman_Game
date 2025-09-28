import random

def load_words_and_quotes(filename):
    """Read words and their quotes from a file into a dictionary"""
    words = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if ":" in line:
                word, quote = line.strip().split(":", 1)
                words[word.strip()] = quote.strip()
    return words

def hangman():
    # Load words and hints
    word_dict = load_words_and_quotes("hangman.txt")
    
    # Pick a random word
    word = random.choice(list(word_dict.keys()))
    hint = word_dict[word]
    
    attempts_left = 6
    
    # Show only the hint + word size
    print("🎮 Welcome to Hangman!")
    print("Hint:", hint)
    print(f"The word has {len(word)} characters (including spaces).")
    print(f"(You have {attempts_left} attempts to guess the whole word)")
    
    while attempts_left > 0:
        guess = input("\nEnter your word guess: ").strip().lower()
        
        if guess == word.lower():
            print(f"\n🎉 Congratulations! You guessed it right → {word}")
            break
        else:
            attempts_left -= 1
            print(f"❌ Wrong guess! Attempts left: {attempts_left}")
    
    if attempts_left == 0:
        print("\n💀 Game Over! The correct word was:", word)

if __name__ == "__main__":
    hangman()
