scores = []
for _ in range(3):
    line = input("Enter the scores: ").split(',')
    player_scores = [int(score) for score in line]
    scores.append(player_scores)
for i in range(3):
    total = sum(scores[i])
    print(f"Player-{i + 1} Score: {total}")
