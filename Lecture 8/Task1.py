# Write a program which is going to take the following input 
# first line has a n value which says how many numbers you are going to get 
# next n lines will the n numbers 
# sample input: 
# 7 
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# sample output: 
# Min: 1 
# Max: 7 
# Sum: 28
n = int(input("How many numbers ?"))
numbers = []
for value in range(1,n+1):
    number = int(input(f"Enter your numbers-{value} numbers: "))
    numbers.append(number)
print(max(numbers))
print(min(numbers))
print(sum(numbers))
