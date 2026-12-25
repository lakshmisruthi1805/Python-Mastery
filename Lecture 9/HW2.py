ids = [1, 2, 3]
prices = [4, 10, 25]

item_id = int(input(" Enter the item id: "))

if item_id in ids:
    new_price = int(input("Enter the new price: "))
    if 1 <= new_price <= 500:
        index = ids.index(item_id)
        prices[index] = new_price
        print(prices)
    else:
        print("Price should be between (1-500).")
else:
    print("Item not found...")