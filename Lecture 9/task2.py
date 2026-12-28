names = [
    ["Alice","Bob","Charlie"],
    ["Alex","David","Eva"],
    ["Grace","Pablo","Lucy"],
]
# for row in names:
#     for col in row:
#         print(col)
rows = len(names)
cols = len(names[0])
for row in range(rows):
    for col in range(cols):
        print(names[row][col],end=" ")
    print()