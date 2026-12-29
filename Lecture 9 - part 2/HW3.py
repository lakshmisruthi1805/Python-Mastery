rows = int(input("Enter the number of rows: "))
field = []
for _ in range(rows):
    row = [int(x) for x in input().split(',') ]
    field.append(row)
total_baskets = 0
for row in field:
    print(*row)
    total_baskets += sum(row)
print(f"Total: {total_baskets}")