names = input("Enter the names: ").split(",")
scores = input("Enter the scores: ").split(",")
target = input("Enter a name from the list: ").split()
names = [name.strip() for name in names]
scores = [score.strip() for score in scores]
if target in names:
  index = names.index(target)
  position = index + 1
  score = scores[index]
  print("-" * 20)
  print(f"Player: {target}")
  print(f"Position: {position}")
  print(f"Score: {score}")
  print("-" * 20)
else:
    print("Player not found...")