def main():
    import random
    incorrect_guesses = 0
    MAX_GUESSES = 6

    def create_mask():
        global mask
        mask = "_____"
        return mask

    def load_words():
        return ["brain", "claim", "fluid", "grand", "rival", "queen", "texas", "peace", "ocean", "irony", "arena", "broke", "prime", "vital", "chalk", "ghost", "clone", "graft", "pedal", ]

    def choose_word():
        wordlist = load_words()
        wordreturner = random.choice(wordlist)
        return wordreturner

    word = choose_word()

    def check_if_won():
        return guess == word

    #def check_if_lost():
        if incorrect_guesses > MAX_GUESSES:
            lost = True
        else: 
            lost  = False
        return lost

    def get_guess(mask, word, incorrect_guesses):
        #incorrect_guesses = increment_incorrect_guesses(incorrect_guesses)
        global guess
        guess = input("choose a 5 letter word \n")
        updatedmask = update_mask(mask=mask, guess=guess, word=word)
        mask = updatedmask
        print(mask)
        #print(f"{incorrect_guesses} out of {MAX_GUESSES} used")
        display()
        return guess

    def update_mask(mask, guess, word):
        mask = list(mask)
        for i in range(5):
            if guess[i] == word[i]:
                mask[i] = word[i]
        return "".join(mask)

    def increment_incorrect_guesses(incorrect_guesses):
        incorrect_guesses += 1
        return incorrect_guesses

    def display():
        if check_if_won() == True:
            print("you won")
        #elif check_if_lost() == True:
            #print("you lost")
        else:
            get_guess(mask, word, incorrect_guesses)

    def setup() -> None:
        get_guess(create_mask(), word, incorrect_guesses)

    setup()

if __name__ == "__main__":
    main()