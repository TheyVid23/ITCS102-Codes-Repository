n = int(input("Enter column: "))

for x in range(1, 11):
    for y in range(1, n + 1):
        print(f"{x:2} x {y:2} = {x * y:2}", end="  ")
    print()