import random
import sys


playerchoice = input("1. Rock\n2. Paper\n3. Scissors\n")

player = int(playerchoice)
if player <1 or player >3:
    sys.exit("you must enter 1,2 or 3")
computer_choice = random.choice("123")
computer = int(computer_choice)
if player == 1 and computer == 3:
    print("player wins")
elif player == 2 and computer == 1: 
    print("player wins")
elif player == 3 and computer == 2: 
    print("player wins")
else :
    print("python wins")

