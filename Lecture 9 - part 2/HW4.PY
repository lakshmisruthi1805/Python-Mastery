island = [["sand","rock","tree","sand"],["rock","gold","sand","tree"],["tree","sand","rock","map"]]
target = input("Enter a word from the list: ")
found = False
for row in range(len(island)):
    for col in range(len(island[row])):
        if island[row][col] == target:
            print(f"Found at row {row}, col {col}")
            found = True
if not found:
    print("Not found...")