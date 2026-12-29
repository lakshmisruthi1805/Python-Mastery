board = [[' ' for _ in range(3)] for _ in range(3)]
row = int(input("Enter the row number: "))
col = int(input("Enter the coloumn number: "))
mark = input("Enter a mark: ")
if 1 <= row <= 3 and 1 <= col <= 3:
    board[row - 1][col - 1] = mark
else:
    print("Invalid row/col number..")
print("board:")
print("+---+---+---+")
for r in range(3):
    print(f"| {board[r][0]} | {board[r][1]} | {board[r][2]} |")
    print("+---+---+---+")