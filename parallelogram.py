n = int(input("Enter column: "))

for x in range(n):
    for s in range(n - 1 - x):
        print(" ", end=" ")
    for y in range(n):
        if x == 0 or x == n - 1 or y == 0 or y == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()