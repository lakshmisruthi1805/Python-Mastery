ids = [1,2]
names = ["Ana","Leo"]
next_id = 3
n = int(input("Enter a new number: "))
for _ in range(n):
    name = input("Enter a new name: ")
    ids.append(next_id)
    names.append(name)
    print(f"Member with id: {next_id} is added..")
    next_id += 1
for i in range(len(ids)):
    print(f"ID: {ids[i]}")
    print(f"Name: {names[i]}")
    print("-" * 20)