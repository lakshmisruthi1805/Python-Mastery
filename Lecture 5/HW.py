from random import randint
JOGGING = 1
CYCLING = 2
YOGA = 3
SWIMMING = 4

READING = 1
PAINTING = 2
COOKING = 3
MOVIE = 4

CRICKET = 1
FOOTBALL = 2
BADMINTON = 3
CARROM = 4 

morning = randint(1,4)
afternoon = randint(1,4)
evening = randint(1,4)
if morning == JOGGING:
    morning = "JOGGING"
elif morning == CYCLING:
    morning = "CYCLING"
elif morning== YOGA:
    morning = "YOGA"   
elif morning == SWIMMING:
    morning = "SWIMMING"

if afternoon == READING:
    afternoon = "READING"
elif afternoon == PAINTING:
    afternoon = "PAINTING"
elif afternoon == COOKING:
    afternoon = "COOKING"
elif afternoon == MOVIE:
    afternoon = "MOVIE"

if evening == CRICKET:
   evening = "CRICKET"
elif evening == FOOTBALL:
    evening = "FOOTBALL"
elif evening == BADMINTON:
    evening = "BADMINTON"
elif evening == CARROM:
    evening = "CARROM"

output = f"""========== WEEKEND PLANNER ==========

morning: {morning}
afternoon: {afternoon}
evening: {evening}

==========================================="""
print(output)