#GUESSING GAME RANDOM WORDS EDITION
import random

animals = ["elephat", "lion",  "horse", "wolf", "monkey", " rabbit",  " rat",  "tiger",  "whale", "goat", "pig", "penguin",  "cheetah", "falcon", " crab"]
fruits = ["apple", "mango", "bANANA", "pawpaw", "watermelon", "pineapple", "grape", "kiwi", "orange", "cucumber", "coconut", "tangerine", "guava"]
items = ["crayon", "pencil", "eraser", "paper", "maker", "ruler", "envelope",  "stapler", "calculator", "notebook", "glue"]

while 1:
    words = animals + fruits + items
    random_word = random.choice(words)
    print("WORD GUESSING GAME")
    if random_word in animals:
        print("Hint:It is an animal")
    elif random_word in fruits:
        print("Hint: It is a fruit")
    else:
        print("Hint: It is an item")

    user_guesses = " "
    chances = 8 

    while chances >0:
        wrong_guess = 0
        for ch in random_word:
            if ch in user_guesses:
                print(ch, end = ' ')
            else:
                wrong_guess+=1
                print('_', end = ' ')    
        if wrong_guess == 0:
            print("\nCongrats.you won. The word is", random_word)
            again = input("do you like to play again? y or n")
            if again == "y":
                break
            else:
                quit()

            
        guess = input("\nMake a guess")
        user_guesses += guess


        if guess not in random_word:
            chances -=1
            print(f"Wrong. You have {chances} more chances")
            if chances == 0:
                print("Game over. You lose. The word is", random_word)
                restart = input("Do you like to play again? y or n")
                if restart == "n":
                    quit()
                