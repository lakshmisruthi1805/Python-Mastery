from random import randint
ARJUN = 1
MEERA = 2
KAVYA = 3
ROHAN = 4
SNEHA = 5
captain = randint(1,5)
vice_captain = randint(1,5)
if captain == vice_captain:
    print("Same student picked twice. Run the program again.")
else:
    if captain == ARJUN:
        print("Captain: Arjun")
    elif captain == MEERA:
        print("Captain: Meera")
    elif captain == KAVYA:
        print("Captain: Kavya")
    elif captain == ROHAN:
        print("Captain: Rohan")
    elif captain == SNEHA:
        print("Captain: Sneha")

if vice_captain == ARJUN:
   print("Vice-Captain: Arjun")
elif vice_captain == MEERA:
    print("Vice-Captain: Meera")
elif vice_captain == KAVYA:
    print("Vice-Captain: Kavya")
elif vice_captain == ROHAN:
    print("Vice-Captain: Rohan")
elif vice_captain == SNEHA:
    print("Vice-Captain: Sneha")