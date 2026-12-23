last_seat = int(input("Last seat: "))
closed_from = int(input("Closed from seat: "))
for seat in range(1, last_seat + 1):
    if seat == closed_from:
       break
    if seat % 3 == 0:
       continue
    print (seat)
