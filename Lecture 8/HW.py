steps = []
for i in range(7):
    steps.append (int(input()))
total_steps = sum(steps)
highest_steps = max(steps)
lowest_steps = min(steps)
best_day = steps.index(highest_steps) + 1
print(f"Total: {total_steps}")
print(f"Highest: {highest_steps}")
print(f"Lowest: {lowest_steps}")
print(f"Best day: {best_day}")