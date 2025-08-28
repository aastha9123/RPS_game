"""
input from user (rock, paper, scissor)
computer choice(computer will choose randomly)
result print


cases:
A- rock
rock =rock =tie
rock = paper = paper win
rock = scissor = rock win

B- paper
paper =paper= tie
paper = rock = paper win
paper = scissor = scissor win

C- Scissor
scissor = scissor = tie
scissor = rock = rock win
scissor = paper = scissor win
"""

import random
item = ["Rock" , "Paper", "Scissor"]

user_choice = input("Enter your move = Rock, Paper, Scissor = ")
comp_choice = random.choice(item)
print(f"user choice = {user_choice}, computer choice ={comp_choice}")
if user_choice == comp_choice:
    print("Both chooses same: = Match Tie")

elif user_choice == "Rock":
    if comp_choice =="Paper":
     print("Paper covers rock = computer")
    else:
        print("Rock smashes Scissor = You win")

elif user_choice == "Paper":
    if comp_choice == "Scissor":
        print("Scissor cut Paper = Computer wins")
    else:
        print("Paper covers Rock = You win")

elif user_choice == "Scissor":
    if comp_choice == "Rock":
        print("Rock smashes Scissors = Computer wins")
    else:
        print("Scissor cut Paper = You win")
