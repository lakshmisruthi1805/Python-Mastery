locker_numbers = [11,12,13]
names = ["Riya","Sam","Omar"]
locker_num = int(input("Enter your locker number:"))
if locker_num in locker_numbers:
    index = locker_numbers.index(locker_num)
    print(f"Locker {locker_num} belongs to {names[index]}")
else:
      print("Locker not found...")