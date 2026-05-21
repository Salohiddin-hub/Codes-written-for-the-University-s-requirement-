import random 
def word_game(length_game):
    list(range(1,length_game))
    user_input= input()
    print(f"I think numbers from 1 to {length_game}. Can you find it?", int(user_input()) )
    while True:
        print(user_input)
        user_input >= length_game
        print("Wrong, the number I thought is higher than this. Try again ")
        break


print(word_game(10))
    # for i in list(range(1,11)):
    #     numbers=[]
#     #     numbers.append(i)
#     print("Let's play word game. I think a number and you will try to find it")
#     numb=int(input("Guess the number"))
#     print(numb)
#     if numb==1:
#         print("Wrong, try again think another number.")
#         pass
#     elif numb==2:
#         print("You found the answer")
# print(word_game())