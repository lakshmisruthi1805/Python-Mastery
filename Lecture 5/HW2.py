from random import randint

BRONZE_POINTS = 10
SILVER_POINTS = 25
GOLD_POINTS = 50

name = input("Enter your name: ")
spin = randint(1, 6)

if spin == 6:
    prize = "Gold"
    points = GOLD_POINTS
elif spin == 4 or spin == 5:
    prize = "Silver"
    points = SILVER_POINTS
else:
    prize = "Bronze"
    points = BRONZE_POINTS
print(f"Player: {name}")
print(f"Wheel stopped at: {spin}")
print(f"Prize: {prize}")
print(f"Points won: {points}")