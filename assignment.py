#guessing game
import random 
number = random.randint(1,100)
guess = 0
print("====WELCOME TO THE GUESSING GAME!!!====")
sum = input("Player name:")



while guess != number:
    guess = int (input("Enter your guess " + " " + sum ))
    if(guess < number):
        print("Guess Higher")
    elif(guess > number ):
        print("Guess Lower")
    else:
        print("YOU WON!!!")
        itel = input("Do you want to play again? (yes/no): ")
        if(itel =="no"):
            print ("Thank you for play with us!")
        else:(itel == "yes")
        print("Let the fun never end!!")
        number = random.randint(1,100)


