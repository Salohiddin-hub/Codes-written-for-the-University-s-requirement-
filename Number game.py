import random

def number_game(n=10):
    numbers=random.randint(1,n)
    print("Let's play finding number game. I will think a number You should found. ")
    guess=int(input( "Guess the number: \n>>> "))
    attempts=0
    while True:
        attempts+=1
        if guess<numbers:
            guess=int(input("Wrong, it is higher than yours. Try again \n>>>"))
        elif guess>numbers:
            guess=int(input("Wrong, it is lower than yours. Try again \n>>>"))
        else:
            print(f"Congratulations! You found my number in {attempts} attempts")
            return attempts

import random
def number_game_PC(n=10):
    input("Let's play finding number game. You will think number and I will find it. press any button \n>>>")   
    attempts=0
    low=1
    high=n
    """The Logic Loop"""
    while True:
        attempts+=1
        if low!=high:
            guess=random.randint(low, high)
        else:
            guess=low
        """User Feedback and Adjusting Boundaries"""           
        answer=input(f"You have thought {guess}: True (t),"
                     f"Number i have thought is higher than it(+) or smaller(-)\n>>>").lower()
        if answer=="-":
            high= guess-1
        elif answer=="+":
            low=guess+1
        else:
            print(f"Congratulations to myself, i have found it in {attempts} attempts")
            return attempts

def play(n=10):
    while True:
        estimates_user=number_game(n)
        estimates_pc=number_game_PC(n)
        if estimates_user>estimates_pc:
            print("I won!")
        elif estimates_user<estimates_pc:
            print("You won!")
        else:
            print("Draw!")
            again=int(input("\nYana o'ynashni xohlaysizmi? Ha(1)/Yo'q(0): "))
        if again != '1':
                print("Thanks for playing!")
                break
play()