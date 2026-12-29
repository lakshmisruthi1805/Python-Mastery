prices = [[5, 5, 6], [7, 8, 9]]
while True:
    row = int(input("Enter the row number: "))
    seat = int(input("Enter the seat number: "))
    print(f"Price: ${prices[row][seat]}")
    
    answer = input()
    if answer == 'y':
        print("=" * 20)
    else:
        print("Goodbye!")
        break