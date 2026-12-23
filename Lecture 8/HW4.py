customers = input().split(",")
n = int(input())
for i in range(n - 1, len(customers), n):
    customer_number = i + 1
    name = customers[i].strip()  
    print(f"Customer {customer_number}: {name} wins a cupcake")