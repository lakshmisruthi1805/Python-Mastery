from random import randint
DIE_MIN = 1
DIE_MAX = 6

WIN_POINTS = 3
TIE_POINTS = 1
LOSS_POINTS = 0

name = input("Enter your name: ")
computer_roll = randint(DIE_MIN, DIE_MAX)
player_roll = randint(DIE_MIN, DIE_MAX)

if player_roll > computer_roll:
    print(f"{name} wins!")
    points = WIN_POINTS
elif player_roll == computer_roll:
    print("It is a tie!")
    points = TIE_POINTS
else:
    print("Computer wins!")
    points = LOSS_POINTS
print(f"Points earned: {points}")