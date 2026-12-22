goal = int(input("Goal: "))
total = 0
days = 0
while True:
    coins = int(input("Coins today: "))
    total += coins
    days += 1
    if total >= goal:
        break
print(f"Goal reached in {days} days")
print(f"Total: {total}")