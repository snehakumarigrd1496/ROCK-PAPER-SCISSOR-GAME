import random
def paper():
    print("You choose paper, Now it's computer's turn:")
    x=["stone","paper","scissor"]
    com_choice=random.choice(x)
    print("computer's choice is:",com_choice)
    if com_choice=="paper":
        print("IT,S A TIE ")
    elif com_choice=="scissor":
        print("COMPUTER WINS ")
    else:
        print("YOU WON THE GAME !!!")