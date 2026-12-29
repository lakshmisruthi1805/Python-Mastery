samosas = [int(x) for x in input("Enter the number of samosas sold: ").split(',')]
juices = [int(x) for x in input("Enter the number of juices sold: ").split(',')]
for i in range(3):
    total = samosas[i] + juices[i]
    print(f"Day-{i + 1} Total: {total}")