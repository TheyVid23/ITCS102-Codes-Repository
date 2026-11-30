from activity25 import taga_triangle
from activity25 import box
from activity25 import sum
from activity25 import my_factorial
import os

while True:
    print("MINI MENU")
    print("SELECT AN OPTION")
    print("1 - TRIANGLE")
    print("2 - SUM OF TWO NUMBERS")
    print("3 - BOX")
    print("4 - FACTORIAL")
    print("5 - EXIT")
    choose = int(input("Which option to go --->   "))

    if choose == 1:
        os.system('cls')
        print("TAGA TRIANGLE")
        size = int(input("SIZE NG TRIANGLE --> "))
        taga_triangle(size)
        continue
    elif choose == 2:
        os.system('cls')
        print("SUM")
        x = int(input("Enter first number: "))
        y = int(input("Enter second number: "))
        print(f"Sum of {x} and {y} is {sum(x, y)}")
        continue
    elif choose == 3:
        os.system('cls')
        print("BOX")
        size = int(input("SIZE NG BOX --> "))
        box(size)
        continue
    elif choose == 4:
        os.system('cls')
        print("FACTORIAL")
        number = int(input("Enter number: "))
        print(f"Factorial of {number} is {my_factorial(number)}")
        continue
    elif choose == 5:
        os.system('cls')
        print("EXITING...")
        break