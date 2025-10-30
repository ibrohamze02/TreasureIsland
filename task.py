print("welcome to treasure island")
print("your mission is to find the treasure")
choice1=input("you entered in a cave with 2 way , where do you want to go type 'left' to left and type 'right' to right\n '")
if choice1 == "left":
    choice2= input("you have come into a river, there's boat waiting for you or you can swim, 'boat' or 'swim'\n  ") .lower()
    if choice2== "boat":
        choice3=input("you arrive in a house with 3 doors ,blue ,yellow and red which one do you choose\n ") .lower()
        if choice3=="red":
            print("you have entered in a house full of fire game over ")
        elif choice3== "blue":
            print("you have been attacked by lions game over ")
        elif choice3== "yellow":
            print("you have found the treasure YOU WIN CONGRATS👋")
        else:
            print("you chose something that doesn't exist game over ")
    else:
        print("you got attacked by a group of aligators")
else:
    print("you meet the cave of bear game over")
