items = input().split(',')
prices = input().split(',')
quantities = input().split(',')
grand_total = 0
for item, price, qty in zip(items, prices, quantities):
    cost = int(price) * int(qty)
    grand_total += cost
    print(f"{item}: ${cost}")
print(f"Grand total: ${grand_total}")