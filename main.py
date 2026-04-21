from paper import paper
from rock import stone
from scissor import scissor






def RPS_game():
    while True:
        print("WELCOME TO THE GAME OF LUCK")
        print("\n 1. stone")
        print("\n 2. paper")
        print("\n 3. scissor")
        print("\n 4. exit")

        choice=int(input("Enter your choice:"))
        if choice==1:
            stone()
        elif choice==2:
            paper()
        elif choice==3:
            scissor()
        elif choice==4:
            print("THANK YOU FOR PLAYING OUR GAME:")
            break
        else:
            print("Invalid choice")

RPS_game()
    
    