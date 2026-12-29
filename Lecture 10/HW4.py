board = [input().strip().split(',') for _ in range(3)]
lines = []
for r in range(3):
    lines.append(board[r])
for c in range(3):
    lines.append([board[0][c], board[1][c], board[2][c]])
lines.append([board[0][0], board[1][1], board[2][2]])
lines.append([board[0][2], board[1][1], board[2][0]])
winner = None
for line in lines:
    if line == ['X', 'X', 'X']:
        winner = 'X'
        break
    elif line == ['0', '0', '0']:
        winner = '0'
        break
if winner:
    print(f"{winner} is winner..")
else:
    print("No winner yet")