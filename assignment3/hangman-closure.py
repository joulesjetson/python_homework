#==============================================
# TASK 4: CLOSURE PRACTICE
#==============================================
def make_hangman(secret_word):
    secret_word = secret_word.lower()
    guesses = []
    def hangman_closure(guess_letter):
        guesses.append(guess_letter.lower())
        guess_word = []
        for letter in secret_word:
            if letter in guesses:
                guess_word.append(letter)
            else:
                guess_word.append("_")
        print("".join(guess_word))
        return "_" not in guess_word
    return hangman_closure


input_secret = input("Pick a secret word: ")
game = make_hangman(input_secret)
user_input = input("Guess a letter: ")
while not game(user_input):
    user_input = input("Guess a letter: ")
print("You got it!")
