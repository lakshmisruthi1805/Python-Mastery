seats = [["-", "-", "-"],["-", "-", "-"]]
booked_count = 0
while booked_count < 3:
    row = int(input())
    seat = int(input())
if row < 1 or row > 2 or seat < 1 or seat > 3:
   print("Invalid seat")
elif seats[row - 1][seat - 1] == "B":
    print("Already booked")
else:
    seats[row - 1][seat - 1] = "B"
    booked_count += 1
for row in seats:
    print(" ".join(row))