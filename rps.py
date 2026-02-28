import random
# r=rock, p=paper, s=scissors
choices= ("r","p","s")
# funtion to get user choice 
def get_user_choice():
    while True:
        choice=input("Rock, paper, or scissors? (r/p/s): ").lower()
        if choice in choices:
            return choice
        else:
            print("Invalid entry!")
# function to compare the choices            
def compare():
    
    if choice==computer:
        print("Tie!")
    elif(choice=="r" and computer=="s"or
         choice=="p" and computer=="r"or
         choice=="s" and computer=="p"):
        print("You won!")
       
    else:
        print("Computer won!")
    
while True:
    choice=get_user_choice()
    computer=random.choice(choices)
    print(f"You chose {choice}\nComputer chose {computer}")

    compare()
    x=True
    while x:
        again=input("Continue? (y/s): ").lower().strip()
        if again=="n":
            print("Thanks for playing!")
            break
        elif (again!="y" and again!="n"):
            print("Unvalid entry")
        else:
            x=False

