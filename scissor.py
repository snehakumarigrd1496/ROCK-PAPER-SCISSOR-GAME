import random
def scissor():
    print("You choose scissor, Now it's computer's turn:")
    x=["stone","paper","scissor"]
    com_choice=random.choice(x)
    print("computer's choice is:",com_choice)
    if com_choice=="scissor":
        print("IT,S A TIE ")
    elif com_choice=="stone":
        print("COMPUTER WINS ")
    else:
        print("YOU WON THE GAME !!!")