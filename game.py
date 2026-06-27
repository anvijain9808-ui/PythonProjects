import random

print("   ROCK PAPER SCISSORS GAME   ")

while True:

    choices = ["rock","paper","scissors"]

    computer = random.choice(choices) 

    user = input("Enter the rock/paper/scissors: ").lower()
    if user == "exit":
        print("Game ended!")
        break

    print("Computer chose: ",computer)

    if user == computer:
        print("Its tie!")

    elif user == "paper":
        if computer == "rock":
            print("You wins!")
        else:
            print("Computer wins!")

    elif user == "scissors":
        if computer == "paper":
            print("You wins!")
        else:
            print("Computer wins!")

    elif user == "rock":
        if computer == "scissors":
            print("You wins!")
        else:
            print("Computer wins!")   

    else:
        print("Invalid choice! pls enter rock/paper/scissors..")         

