"""
David Anthony P. Balubal
BSIT 1C
ITCS102: Fundamentals of Computer Programming

This is the compilation of the accumulated activities,
code challenges, and sample programs from the course ITCS102.
This is done in compliance with the final project requirements for the course, and it is a menu-driven program that
allows the user to select and run various activities, code challenges, and sample programs.
"""

import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def welcome_menu():
    clear()
    print("=" * 55)
    print("      WELCOME TO DAVID'S PYTHON LEARNING PROGRAM")
    print("=" * 55)

    name = input("What is your name? ").strip()
    if not name:
        name = "Friend"

    while True:
        clear()
        print("=" * 55)
        print(f"      Hello, {name}! Welcome to the program.")
        print("=" * 55)
        print("Are you a Python beginner?")
        print("1. Yes, I am a Python beginner")
        print("2. No, I am not a Python beginner")
        print("0. Exit")
        choice = input("\nChoose: ").strip()

        clear()
        if choice == "1":
            print(f"Great, {name}! Let's start from the basics. Enjoy!")
            input("\nPress Enter to continue...")
            return True
        elif choice == "2":
            while True:
                clear()
                print("=" * 55)
                print(f"      Hello, {name}! You selected: Not a beginner.")
                print("=" * 55)
                print("1. Proceed to the program")
                print("2. Go back")
                print("0. Exit")
                sub = input("\nChoose: ").strip()

                clear()
                if sub == "1":
                    print(f"Alright, {name}! Proceeding to the program.")
                    input("\nPress Enter to continue...")
                    return True
                elif sub == "2":
                    break
                elif sub == "0":
                    print(f"\nNo problem, {name}. Goodbye!")
                    return False
                else:
                    print("Invalid choice.")
                    input("\nPress Enter to continue...")
        elif choice == "0":
            print(f"\nNo problem, {name}. Goodbye!")
            return False
        else:
            print("Invalid choice.")
            input("\nPress Enter to continue...")

def a1_hello():
    clear()
    print("=" * 50)
    print("      A1. HELLO WORLD ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The print() function displays output to the screen.\n"
          "It is the most basic output function in Python and is\n"
          "used to show text, numbers, and other values to the\n"
          "user. It accepts multiple arguments and optional\n"
          "parameters like sep and end to control formatting.")
    input("\nPress Enter to continue...")
    print("Hello World and Hello to my significant one")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        msg = input("Your greeting: ")
        print(msg)
        input("\nPress Enter to continue...")

def a2_datatypes():
    clear()
    print("=" * 50)
    print("      A2. DATA TYPES ")
    print("=" * 50)
    print("DEFINITION:\n"
          "Data types classify how Python stores and interprets\n"
          "values. The four basic types are string (text in quotes),\n"
          "boolean (True or False), integer (whole numbers), and\n"
          "float (numbers with decimals). Using the wrong type can\n"
          "cause errors or unexpected results.")
    input("\nPress Enter to continue...")
    name = "Juan Dela Cruz"
    is_handsome = True
    house_number = 17
    shoe_size = 7.6
    print(f"String:  {name}")
    print(f"Boolean: {is_handsome}")
    print(f"Integer: {house_number}")
    print(f"Float:   {shoe_size}")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        print("REMINDER: Always use a quote for strings, no quotes for numbers, and True/False for booleans.")
        try:
            val = eval(input("Enter a value: "))
            print(f"{val!r} -> {type(val).__name__}")
        except Exception as e:
            print(f"Error: {e}")
        input("\nPress Enter to continue...")

def a3_escape():
    clear()
    print("=" * 50)
    print("   A3. ESCAPE SEQUENCES ")
    print("=" * 50)
    print("DEFINITION:\n"
          "Escape sequences are backslash combinations that represent\n"
          "special characters. \\n creates a new line, \\t inserts a\n"
          "tab, \\r returns the cursor to the line start, \\\\ prints\n"
          "a backslash, \\\" prints a double quote, and \\b moves back\n"
          "one space. They are essential for formatting text output.")
    input("\nPress Enter to continue...")
    motto = ("The Quick \rBrown Fox Jumps\t\t\t over the Lazy Dog. A \n"
             "negative mind would never\b\b\b\b\b give you a \\positive\" life")
    print(motto)
    input("\nPress Enter to continue...")
    print(r"\n  = new line")
    print(r"\t  = tab")
    print(r"\r  = carriage return")
    print(r"\\  = backslash")
    print(r"\"  = double quote")
    print(r"\b  = backspace")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        seq = input("Enter a sentence with escape sequence/s: ")
        seq = seq.replace("\\n", "\n")
        seq = seq.replace("\\t", "\t")
        seq = seq.replace("\\r", "\r")
        seq = seq.replace("\\b", "\b")
        seq = seq.replace("\\\\", "\\")
        seq = seq.replace('\\"', '"')
        print(seq)
        input("\nPress Enter to continue...")

def a4_eval_type():
    clear()
    print("=" * 50)
    print("      A4. eval() & type() ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The eval() function evaluates a string as a Python\n"
          "expression and returns the result, while type() returns\n"
          "the class of an object. Together they help understand\n"
          "how Python handles user input, since input() always\n"
          "returns a string and eval() converts it to the\n"
          "appropriate type automatically.")
    input("\nPress Enter to continue...")
    try:
        x = eval(input("Enter a number --> "))
        total = x + 5
        print(f"type(x) = {type(x)}")
        print(f"x + 5 = {total}")
    except Exception as e:
        print(f"Error: {e}")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            x = eval(input("Enter a number: "))
            print(f"{x} + 5 = {x + 5}")
        except Exception as e:
            print(f"Error: {e}")
        input("\nPress Enter to continue...")

def a5_strings():
    clear()
    print("=" * 50)
    print("      A5. STRING CONCATENATION ")
    print("=" * 50)
    print("DEFINITION:\n"
          "String concatenation joins two or more strings into a\n"
          "new string using the plus operator or the plus-equals\n"
          "compound assignment. The plus-equals operator is useful\n"
          "for building a string incrementally, such as\n"
          "constructing a sentence from words or accumulating user\n"
          "input into a single message.")
    input("\nPress Enter to continue...")
    hobbies = ""
    for h in ("reading", "coding", "gaming"):
        hobbies += h + ", "
    print(f"So, my hobbies are {hobbies[:-2]}.")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        hobbies = ""
        h = input("What are your hobbies --> "); hobbies += h + ", "
        h = input("What else --> ");              hobbies += h + ", "
        h = input("What else --> ");              hobbies += h + "."
        print(f"So, my hobbies are {hobbies}")
        input("\nPress Enter to continue...")

def a6_ascii():
    clear()
    print("=" * 50)
    print("      A6. ASCII ART ")
    print("=" * 50)
    print("DEFINITION:\n"
          "ASCII art uses printable characters to create visual\n"
          "images and patterns. In Python, it is created by\n"
          "printing carefully arranged strings of asterisks,\n"
          "spaces, and tabs to form shapes, borders, and banners,\n"
          "which is a fun way to practice string manipulation and\n"
          "understand how print() handles whitespace.")
    input("\nPress Enter to continue...")
    print("\t\t\t\t\t\t\t\t\t\t\t\t\t*")
    print("\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*")
    print("\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*")
    print("\t\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t*")
    print('\t\t\t\t\t\t\t\t\t*\t\t\tHi! My name is\t\t\t\t*')
    print('\t\t\t\t\t\t\t\t\t\t*\t\\"DAVID ANTHONY P BALUBAL"\\\t\t*')
    print("\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*")
    print("\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*")
    print("\t\t\t\t\t\t\t\t\t\t\t\t\t*")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        name = input("Enter your name: ")
        width = len(name) + 4
        print("+" + "-" * width + "+")
        print("|  " + name + "  |")
        print("+" + "-" * width + "+")
        input("\nPress Enter to continue...")

def b1_arithmetic():
    clear()
    print("=" * 50)
    print("      B1. ARITHMETIC OPERATORS")
    print("=" * 50)
    print("DEFINITION:\n"
          "Arithmetic operators perform mathematical calculations on\n"
          "numbers: addition (+), subtraction (-), multiplication\n"
          "(*), division (/), floor division (//), modulo (%), and\n"
          "exponentiation (**). Division always returns a float,\n"
          "floor division returns the integer quotient, modulo\n"
          "returns the remainder, and exponentiation raises a\n"
          "number to a power.")
    input("\nPress Enter to continue...")
    a, b = 23, 4
    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    print(f"{a} / {b} = {a / b}")
    try:
        power = a ** b
    except OverflowError:
        power = "result too large to display"
    print(f"{a} ** {b} = {power}")
    print(f"{a} // {b} = {a // b}")
    print(f"{a} % {b} = {a % b}")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            a = float(input("First: "))
            b = float(input("Second: "))
        except ValueError:
            print("Please enter numbers.")
            input("\nPress Enter to continue...")
            return
        print(f"{a} + {b} = {a + b}")
        print(f"{a} - {b} = {a - b}")
        print(f"{a} * {b} = {a * b}")
        print(f"{a} / {b} = {a / b}")
        try:
            power = a ** b
        except OverflowError:
            power = "result too large to display"
        print(f"{a} ** {b} = {power}")
        print(f"{a} // {b} = {a // b}")
        print(f"{a} % {b} = {a % b}")
        input("\nPress Enter to continue...")

def b2_assignment():
    clear()
    print("=" * 50)
    print("      B2. COMPOUND ASSIGNMENT")
    print("=" * 50)
    print("DEFINITION:\n"
          "Compound assignment operators combine an arithmetic\n"
          "operation with an assignment in one step, so total += 5\n"
          "is equivalent to total = total + 5. Python supports this\n"
          "for addition, subtraction, multiplication, division,\n"
          "floor division, modulo, and exponentiation. This\n"
          "activity demonstrates how a running total changes after\n"
          "each operation.")
    input("\nPress Enter to continue...")
    total = 0
    print(f"Start: total = {total}")
    for op in ["+", "+", "+", "+", "-", "-", "*", "*", "/", "/"]:
        try:
            n = float(input(f"total {op}= ? : "))
        except ValueError:
            print("Skipping invalid input.")
            continue
        if op == "+":   total += n
        elif op == "-": total -= n
        elif op == "*": total *= n
        elif op == "/":
            if n == 0:
                print("Cannot divide by zero.")
                continue
            total /= n
        print(f"  total = {total}")
    print(f"Final total: {total}")
    input("\nPress Enter to continue...")

def b3_relational():
    clear()
    print("=" * 50)
    print("      B3. RELATIONAL OPERATORS ")
    print("=" * 50)
    print("DEFINITION:\n"
          "Relational operators compare two values and return True\n"
          "or False. The greater-than, less-than,\n"
          "greater-than-or-equal-to, and less-than-or-equal-to\n"
          "operators compare numbers, while equality and inequality\n"
          "work on both numbers and strings. These operators are\n"
          "the building blocks of conditional statements and loops.")
    input("\nPress Enter to continue...")
    x, y = 67, 76
    t1, t2 = "Mamamo", "mamamo"
    print(f"{x} > {y} = {x > y}")
    print(f"{x} < {y} = {x < y}")
    print(f"{x} >= {y} = {x >= y}")
    print(f"{x} <= {y} = {x <= y}")
    print(f"{x} == {y} = {x == y}")
    print(f"{t1} == {t2} = {t1 == t2}")
    print(f"{x} != {y} = {x != y}")
    print(f"{t1} != {t2} = {t1 != t2}")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            a = int(input("First: "))
            b = int(input("Second: "))
            print(f"{a} > {b}  = {a > b}")
            print(f"{a} < {b}  = {a < b}")
            print(f"{a} == {b} = {a == b}")
            print(f"{a} != {b} = {a != b}")
        except ValueError:
            print("Please enter integers.")
        input("\nPress Enter to continue...")

def b4_logical():
    clear()
    print("=" * 50)
    print("      B4. LOGICAL OPERATORS")
    print("=" * 50)
    print("DEFINITION:\n"
          "Logical operators combine multiple boolean expressions\n"
          "into one. The and operator returns True only when both\n"
          "operands are true, the or operator returns True when at\n"
          "least one is true, and the not operator inverts the\n"
          "truth value. These operators are crucial for building\n"
          "complex conditions in if statements and loops.")
    input("\nPress Enter to continue...")
    a, b, c = 4, 30, 23
    print(f"a > b or c < a = {a > b or c < a}")
    print(f"a > b or c < a and c == b = {a > b or c < a and c == b}")
    print(f"c < a and c == b = {c < a and c == b}")
    print(f"not(c < a and c == b) = {not(c < a and c == b)}")
    input("\nPress Enter to continue...")
    print("\n--- TRUTH TABLE ---")
    for t in (True, False):
        for f in (True, False):
            print(f"{t} and {f} = {t and f} | {t} or {f} = {t or f} | not {t} = {not t}")
    input("\nPress Enter to continue...")

def b5_money():
    clear()
    print("=" * 50)
    print("      B5. MONEY BREAKDOWN ")
    print("=" * 50)
    print("DEFINITION:\n"
          "This activity demonstrates floor division and modulo by\n"
          "breaking a monetary amount into Philippine peso bills and\n"
          "coins. Floor division calculates how many times each\n"
          "denomination fits, while modulo calculates what remains.\n"
          "Iterating from largest to smallest produces an exact\n"
          "breakdown of any amount.")
    input("\nPress Enter to continue...")
    try:
        money = int(input("Enter money deposited: "))
    except ValueError:
        print("Please enter an integer.")
        input("\nPress Enter to continue...")
        return
    print("=" * 40)
    print(f"Money deposited: {money}")
    remaining = money
    for d in [1000, 500, 200, 100, 50, 20, 10, 5, 1]:
        count = remaining // d
        remaining = remaining % d
        print(f"{d:>5} = {count}")
    print("=" * 40)
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            money = int(input("Enter amount: "))
        except ValueError:
            print("Please enter an integer.")
            input("\nPress Enter to continue...")
            return
        print("=" * 40)
        print(f"Money deposited: {money}")
        remaining = money
        for d in [1000, 500, 200, 100, 50, 20, 10, 5, 1]:
            count = remaining // d
            remaining = remaining % d
            print(f"{d:>5} = {count}")
        print("=" * 40)
        input("\nPress Enter to continue...")

def c1_if_else():
    clear()
    print("=" * 50)
    print("      C1. IF / ELSE ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The if/else statement is the most basic conditional\n"
          "control flow in Python, executing one block when a\n"
          "condition is true and another when it is false. In this\n"
          "login demo, the program compares entered credentials\n"
          "against stored values and prints ACCESS GRANTED or\n"
          "ACCESS DENIED, illustrating how programs respond\n"
          "differently to different inputs.")
    input("\nPress Enter to continue...")
    username, password = "userako", "davidmapagmahalx3d"
    u = input("Input username --> ")
    p = input("Input password --> ")
    if u == username and p == password:
        print("ACCESS GRANTED")
    else:
        print("ACCESS DENIED")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            n = int(input("Enter a number: "))
            if n % 2 == 0:
                print(f"{n} is EVEN")
            else:
                print(f"{n} is ODD")
        except ValueError:
            print("Please enter an integer.")
        input("\nPress Enter to continue...")

def c2_getpass():
    clear()
    print("=" * 50)
    print("      C2. IF/ELSE + getpass ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The getpass module securely accepts password input by\n"
          "hiding characters as the user types, preventing\n"
          "passwords from being displayed on screen. This activity\n"
          "combines getpass with an if/else statement for a simple\n"
          "login check and falls back to regular input if getpass\n"
          "is unavailable, demonstrating best practices for\n"
          "authentication.")
    input("\nPress Enter to continue...")
    try:
        import getpass
        pw_input = getpass.getpass
    except ImportError:
        print("getpass unavailable; falling back to input().")
        pw_input = input
    username, password = "userako", "davidmapagmahalx3d"
    try:
        u = pw_input("Input username --> ")
    except Exception:
        u = input("Input username --> ")
    p = input("Input password --> ")
    if u == username and p == password:
        print("ACCESS GRANTED")
    else:
        print("ACCESS DENIED")
    input("\nPress Enter to continue...")

def c3_if_elif():
    clear()
    print("=" * 50)
    print("      C3. IF / ELIF / ELSE ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The if/elif/else chain chooses among multiple mutually\n"
          "exclusive branches by evaluating conditions in sequence\n"
          "and executing only the first one that is true. This age\n"
          "bracket classifier checks a person's age against a series\n"
          "of ranges from infant to senior, printing the\n"
          "corresponding category and demonstrating how one input\n"
          "can lead to many possible outputs.")
    input("\nPress Enter to continue...")
    try:
        age = int(input("Age --> "))
    except ValueError:
        print("Please enter an integer.")
        input("\nPress Enter to continue...")
        return
    if 1 <= age <= 5:       print("INFANT")
    elif 6 <= age <= 12:    print("KID")
    elif 13 <= age <= 19:   print("TEENAGER")
    elif 20 <= age <= 29:   print("EARLY ADULT")
    elif 30 <= age <= 45:   print("ADULT")
    elif 46 <= age <= 59:   print("LATE ADULT")
    elif 60 <= age <= 150:  print("SENIOR")
    elif age >= 151:        print("IMMORTAL")
    else:                   print("INVALID")
    input("\nPress Enter to continue...")

def c4_nested():
    clear()
    print("=" * 50)
    print("      C4. NESTED CONDITIONALS")
    print("=" * 50)
    print("DEFINITION:\n"
          "Nested conditionals are if statements placed inside other\n"
          "if statements, allowing a hierarchy of decisions where\n"
          "later checks depend on earlier outcomes. This loan\n"
          "interest calculator first checks baseline criteria of age\n"
          "and employment, then examines credit score and income to\n"
          "determine the interest rate, mirroring real-world layered\n"
          "decision-making.")
    input("\nPress Enter to continue...")
    try:
        age = int(input("Age: "))
        employed = input("Employed? (Y/N) --> ").strip().lower() == "y"
        credit = int(input("Credit score: "))
        income = float(input("Annual income: "))
        collateral = input("Collateral? (Y/N) --> ").strip().lower() == "y"
    except ValueError:
        print("Invalid input.")
        input("\nPress Enter to continue...")
        return
    if 21 <= age < 60 and employed:
        print("You pass the baseline criteria")
        if credit >= 750:
            if income >= 100000:
                print("High credit + high salary. Interest = 4.5")
            else:
                print("High credit + okay salary. Interest = 5.0")
        elif 600 <= credit < 750:
            if collateral:
                print("Fair credit + collateral. Interest = 7.0")
            elif income < 40000:
                print("Fair credit, no collateral, low income. Interest = 9.5")
        else:
            print("Rejected: Credit score too low")
    else:
        print("Rejected: Fails baseline criteria")
    input("\nPress Enter to continue...")
    ans = input("\nTry the shipping fee calculator? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            name = input("Sender name: ")
            item = input("Order: ")
            fragile = input("Fragile? (yes/no) --> ").strip().lower() == "yes"
            weight = float(input("Weight (kg): "))
            distance = float(input("Distance (km): "))
            express = input("Express? (yes/no) --> ").strip().lower() == "yes"
            intl = input("International? (yes/no) --> ").strip().lower() == "yes"
        except ValueError:
            print("Invalid input.")
            input("\nPress Enter to continue...")
            return
        base = (weight * 2.5) + (distance * 0.15)
        if distance <= 100 and weight <= 2 and not express and not intl:
            total = 0
        elif intl and express:
            total = (base * 1.4) + 50
        elif weight > 20 and intl or express:
            total = (base * 1.2) + 25
        elif distance > 1000 or weight > 30:
            total = base + 30
        else:
            total = base
        shipping = total - base
        print(f"Sender: {name} | Order: {item}")
        print(f"Fragile: {fragile} | Weight: {weight}kg | Distance: {distance}km")
        print(f"Express: {express} | International: {intl}")
        print(f"Base: PHP {base:.2f} | Shipping: PHP {shipping:.2f} | Total: PHP {total:.2f}")
        input("\nPress Enter to continue...")
    ans = input("\nTry the business loan reviewer? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            age = int(input("Owner age: "))
            revenue = float(input("Monthly revenue: "))
            credit = int(input("Credit score: "))
            years = float(input("Years in business: "))
            defaults = input("Bankruptcy? (Y/N) --> ").strip().lower() == "y"
            collateral_name = input("Collateral name: ")
            collateral_val = float(input("Collateral value: "))
        except ValueError:
            print("Invalid input.")
            input("\nPress Enter to continue...")
            return
        max_loan = 0.0
        base_fee = 0.0
        if age >= 21 and years >= 2 and not defaults:
            print("YOU PASSED THE BASELINE REQUIREMENTS")
            if credit >= 720:
                max_loan = revenue * 3
                print(f"Max loan: {max_loan}")
                if revenue >= 50000:
                    base_fee = max_loan * 0.015
                else:
                    base_fee = max_loan * 0.025
                print(f"Base fee rate: {base_fee}")
                if collateral_val >= max_loan:
                    print("Collateral is sufficient")
                else:
                    print(f"Rejected: Insufficient collateral for {collateral_name}")
                surcharge = base_fee * max_loan
                if int(collateral_val) % 5000 != 0:
                    surcharge += 250
                    print(f"Additional fee. Surcharge: {surcharge}")
            elif 620 <= credit < 720:
                max_loan = revenue * 1.5
                print(f"Max loan: {max_loan}")
                if years >= 5:
                    base_fee = max_loan * 0.02
                else:
                    base_fee = max_loan * 0.035
                print(f"Base fee rate: {base_fee}")
                if collateral_val >= max_loan:
                    print("Collateral is sufficient")
                else:
                    print(f"Rejected: Insufficient collateral for {collateral_name}")
                surcharge = base_fee * max_loan
                if int(collateral_val) % 5000 != 0:
                    surcharge += 250
                    print(f"Additional fee. Surcharge: {surcharge}")
            elif credit < 620:
                print("YOUR CREDIT SCORE IS TOO LOW")
        else:
            print("YOU DID NOT PASS THE BASELINE REQUIREMENTS")
        input("\nPress Enter to continue...")

def d1_for_basic():
    clear()
    print("=" * 50)
    print("   D1. FOR LOOP BASIC ")
    print("=" * 50)
    print("DEFINITION:\n"
          "A for loop repeats a block of code a specific number of\n"
          "times, iterating over a sequence such as a range of\n"
          "numbers, a string, or a list. The range(n) function\n"
          "generates numbers from 0 to n-1, making it easy to run a\n"
          "loop exactly n times. For loops are fundamental for\n"
          "automating repetitive tasks.")
    input("\nPress Enter to continue...")
    for _ in range(18):
        print("You the best!")
    print("You know right")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            n = int(input("Times: "))
        except ValueError:
            print("Please enter an integer.")
            input("\nPress Enter to continue...")
            return
        phrase = input("Phrase: ")
        for _ in range(n):
            print(phrase)
        input("\nPress Enter to continue...")

def d2_for_range():
    clear()
    print("=" * 50)
    print("   D2. FOR + range(start, stop) ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The range() function with two arguments generates numbers\n"
          "starting at the first argument and stopping just before\n"
          "the second. This sequence controls how many times a for\n"
          "loop runs. Understanding start and stop parameters is\n"
          "essential for writing loops that process the correct\n"
          "number of items.")
    input("\nPress Enter to continue...")
    for c in range(1, 11):
        print(c, "- I love myself")
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            start = int(input("Start: "))
            stop = int(input("Stop: "))
        except ValueError:
            print("Please enter integers.")
            input("\nPress Enter to continue...")
            return
        for i in range(start, stop):
            print(i)
        input("\nPress Enter to continue...")

def d3_for_step():
    clear()
    print("=" * 50)
    print("   D3. FOR + range(step) ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The range() function with three arguments adds a step\n"
          "parameter that determines the difference between\n"
          "consecutive values, allowing custom spacing or reverse\n"
          "order when the step is negative. This example steps\n"
          "through odd numbers from one to eleven, demonstrating\n"
          "how the step parameter can skip values and create\n"
          "non-consecutive sequences.")
    input("\nPress Enter to continue...")
    for u in range(1, 12, 2):
        print(u, end="hehe")
    print()
    input("\nPress Enter to continue...")
    ans = input("\nTry it yourself? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            start = int(input("Start: "))
            stop = int(input("Stop: "))
            step = int(input("Step: "))
        except ValueError:
            print("Please enter integers.")
            input("\nPress Enter to continue...")
            return
        if step == 0:
            print("Step cannot be 0.")
            input("\nPress Enter to continue...")
            return
        for i in range(start, stop, step):
            print(i, end=" ")
        print()
        input("\nPress Enter to continue...")

def d4_nested_for():
    clear()
    print("=" * 50)
    print("   D4. NESTED FOR ")
    print("=" * 50)
    print("DEFINITION:\n"
          "Nested for loops are loops inside other loops, where the\n"
          "inner loop runs completely for each iteration of the\n"
          "outer loop. This example uses the outer loop for rows and\n"
          "the inner loop for columns to produce a ten-by-ten grid,\n"
          "demonstrating how nested loops process two-dimensional\n"
          "data like matrices and tables.")
    input("\nPress Enter to continue...")
    for x in range(1, 10):
        for _ in range(10, 0, -1):
            print(x, end="  ")
        print("Kalokohan")
    input("\nPress Enter to continue...")
    print("\n--- HALF TRIANGLE ---")
    for x in range(5):
        for y in range(x):
            print(y, end=" ")
        print()
    input("\nPress Enter to continue...")
    ans = input("\nTry a custom grid? (yes/no) --> ").strip().lower()
    if ans == "yes":
        try:
            rows = int(input("Rows: "))
            cols = int(input("Cols: "))
        except ValueError:
            print("Please enter integers.")
            input("\nPress Enter to continue...")
            return
        for r in range(rows):
            for c in range(cols):
                print(f"({r},{c})", end=" ")
            print()
        input("\nPress Enter to continue...")

def d5_patterns():
    clear()
    print("=" * 50)
    print("   D5. NESTED LOOPS - PATTERNS")
    print("=" * 50)
    print("DEFINITION:\n"
          "Pattern programs use nested loops with carefully\n"
          "controlled bounds and conditional printing to generate\n"
          "geometric shapes such as triangles, diamonds, and grids.\n"
          "Each pattern demonstrates how loop variables interact\n"
          "and how conditions inside loops can selectively print\n"
          "characters to produce visually structured output.")
    input("\nPress Enter to continue...")
    print("\n--- TRIANGLE ---")
    for x in range(10, 1, -1):
        for _ in range(1, x):
            print("*", end=" ")
        print()
    input("\nPress Enter to continue...")
    print("\n--- X PATTERN ---")
    for x in range(5):
        for y in range(5):
            if x + y == 4 or x == y:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
    input("\nPress Enter to continue...")
    print("\n--- DIAMOND ---")
    n = 7
    for x in range(n):
        d = abs(x - n // 2)
        for y in range(n):
            if d <= y <= n - 1 - d and (y - d) % 2 == 0:
                print("*", end="  ")
            else:
                print(" ", end="  ")
        print()
    input("\nPress Enter to continue...")

def d6_while_flag():
    clear()
    print("=" * 50)
    print("   D6. WHILE WITH FLAG ")
    print("=" * 50)
    print("DEFINITION:\n"
          "A while loop with a boolean flag repeats a block of code\n"
          "as long as the flag remains true. This login loop keeps\n"
          "asking for credentials until the correct username and\n"
          "password are entered or the user presses Enter twice to\n"
          "exit, demonstrating how a flag controls loop termination.")
    input("\nPress Enter to continue...")
    u, p = "hehe", "mama mo"
    is_login = False
    while not is_login:
        username = input("Username --> ")
        password = input("Password --> ")
        if username == "" and password == "":
            print("Returning to sub-menu...")
            break
        if u == username and p == password:
            print("LOGIN SUCCESSFUL")
            is_login = True
        else:
            print("LOGIN DENIED")
    input("\nPress Enter to continue...")

def d7_while_break():
    clear()
    print("=" * 50)
    print("   D7. WHILE + BREAK/CONTINUE ")
    print("=" * 50)
    print("DEFINITION:\n"
          "The break statement exits a loop immediately, while\n"
          "continue skips the rest of the current iteration and\n"
          "moves to the next one. This sum-with-three-tries example\n"
          "uses break when the user enters zero and continue to\n"
          "skip invalid input, demonstrating how these statements\n"
          "control loop flow.")
    input("\nPress Enter to continue...")
    total = 0
    tries = 3
    while tries > 0:
        try:
            x = int(input("Number (0 to stop) --> "))
        except ValueError:
            print("Please enter an integer.")
            continue
        if x == 0:
            print("LOOP TERMINATED")
            print(f"Your total is {total}")
            break
        total += x
        tries -= 1
        print(f"Current total: {total} | Tries left: {tries}")
    input("\nPress Enter to continue...")

def e1_list_basics():
    clear()
    print("=" * 50)
    print("   E1. LIST BASICS ")
    print("=" * 50)
    print("DEFINITION:\n"
          "Lists are ordered, mutable collections that can hold\n"
          "items of any type. This activity demonstrates common list\n"
          "methods: append adds to the end, insert adds at a\n"
          "specific index, pop removes and returns an item, and\n"
          "remove deletes the first matching value. Indexing and\n"
          "slicing access individual items or sublists.")
    input("\nPress Enter to continue...")
    basket = ["apple", "grapes", "pineapple", "period cramps", "mangoo", "jho"]
    print(f"Initial: {basket}")
    for item in ["moon rabbit", "wind archer"]:
        basket.append(item)
    print(f"After append: {basket}")
    basket.insert(1, "longgan")
    print(f"After insert: {basket}")
    basket.pop(0)
    print(f"After pop(0): {basket}")
    if "grapes" in basket:
        basket.remove("grapes")
    print(f"After remove: {basket}")
    print(f"basket[6] = {basket[6]}")
    print(f"basket[0] = {basket[0]}")
    print(f"basket[-1] = {basket[-1]}")
    print(f"basket[0:5] = {basket[0:5]}")
    input("\nPress Enter to continue...")

def e2_list_categories():
    clear()
    print("=" * 50)
    print("   E2. LIST CATEGORIZATION ")
    print("=" * 50)
    print("DEFINITION:\n"
          "This activity categorizes anime titles into multiple\n"
          "lists based on genre, demonstrating how to maintain\n"
          "several separate lists and route user input to the\n"
          "correct one. It also checks for duplicates before\n"
          "adding, showing how membership testing with 'in' works\n"
          "in practice.")
    input("\nPress Enter to continue...")
    shonen = []
    korean = []
    isekai = []
    adventure = []
    fantasy = []
    while True:
        ans = input("Watch/read anime? (yes/no) --> ").strip().lower()
        if ans != "yes":
            print("Goodbye!")
            break
        print("\n1. Shonen  2. Korean  3. Isekai  4. Adventure  5. Fantasy")
        pick = input("Input > ").strip()
        if pick == "1":
            name = "Shonen"
            target = shonen
        elif pick == "2":
            name = "Korean"
            target = korean
        elif pick == "3":
            name = "Isekai"
            target = isekai
        elif pick == "4":
            name = "Adventure"
            target = adventure
        elif pick == "5":
            name = "Fantasy"
            target = fantasy
        else:
            print("Invalid choice.")
            continue
        title = input(f"Title for {name}: ").capitalize()
        if title in target:
            print(f"'{title}' is already in your {name} list.")
        else:
            target.append(title)
            print(f"Added! {name} list: {target}")
    input("\nPress Enter to continue...")

def e3_jeepney():
    clear()
    print("=" * 50)
    print("   E3. JEEPNEY MANAGER ")
    print("=" * 50)
    print("DEFINITION:\n"
          "This jeepney seat manager simulates a passenger list with\n"
          "fixed capacity, using append to board at the back,\n"
          "insert(0) for priority seating, remove by name, and pop\n"
          "to disembark from either end. It demonstrates how list\n"
          "operations can model real-world scenarios and how a\n"
          "running total tracks accumulated fares.")
    input("\nPress Enter to continue...")
    route = ["Terminal", "Perez Park", "Pacific Mall"]
    passengers = []
    SEATS, FARE = 6, 13
    total = 0
    while True:
        print(f"\nPassengers: {passengers} ({len(passengers)}/{SEATS})")
        print("1 Sakay  2 Priority  3 Para po!  4 Baba sa pinto  5 Baba sa harap")
        print("6 Seat check  7 Balikan  8 Exit")
        c = input("Choice: ").strip()

        if c == "1":
            if len(passengers) == SEATS:
                print("Puno na!")
            else:
                name = input("Name: ")
                passengers.append(name)
                total += FARE
                print(f"{name} boarded at the back.")
        elif c == "2":
            if len(passengers) == SEATS:
                print("Puno na!")
            else:
                name = input("Name: ")
                passengers.insert(0, name)
                total += FARE
                print(f"{name} took the priority seat.")
        elif c == "3":
            name = input("Who is getting off? ")
            if name in passengers:
                passengers.remove(name)
                print(f"{name} got off. Ingat!")
            else:
                print(f"{name} is not on this jeep.")
        elif c == "4":
            if not passengers:
                print("The jeep is empty.")
            else:
                print(f"{passengers.pop()} got off at the door.")
        elif c == "5":
            if not passengers:
                print("The jeep is empty.")
            else:
                print(f"{passengers.pop(0)} got off at the front.")
        elif c == "6":
            i = 0
            while i < len(passengers):
                print(f"Seat {i+1}: {passengers[i]}")
                i += 1
        elif c == "7":
            route.reverse()
            print(f"Route: {route}")
        elif c == "8":
            print(f"Total fare today: {total}")
            break
        else:
            print("Invalid choice.")
    input("\nPress Enter to continue...")

def taga_triangle(number):
    for x in range(number, 0, -1):
        for _ in range(1, x + 1):
            print("*", end=" ")
        print()

def sum_two(x, y):
    return x + y

def box(size):
    for x in range(size + 1):
        for y in range(size + 1):
            if y == 0 or x == 0 or y == size or x == size:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

def my_factorial(number):
    fact = 1
    for x in range(number, 0, -1):
        fact *= x
    return fact

def f1_function_library():
    clear()
    print("=" * 50)
    print("   F1. FUNCTION LIBRARY")
    print("=" * 50)
    print("DEFINITION:\n"
          "A function is a reusable block of code that performs a\n"
          "specific task and can be called multiple times. This\n"
          "library contains four functions: taga_triangle prints a\n"
          "triangle, sum_two adds two numbers, box draws a hollow\n"
          "square, and my_factorial computes a factorial. Each\n"
          "demonstrates parameters, loops, and return values.")
    input("\nPress Enter to continue...")
    print("1 - TRIANGLE")
    print("2 - SUM OF TWO NUMBERS")
    print("3 - BOX")
    print("4 - FACTORIAL")
    try:
        choose = int(input("\nWhich option to go ---> "))
    except ValueError:
        print("Please enter a number.")
        input("\nPress Enter to continue...")
        return
    clear()
    if choose == 1:
        try:
            size = int(input("SIZE NG TRIANGLE --> "))
            taga_triangle(size)
        except ValueError:
            print("Please enter an integer.")
    elif choose == 2:
        try:
            x = int(input("Enter first number: "))
            y = int(input("Enter second number: "))
            print(f"Sum of {x} and {y} is {sum_two(x, y)}")
        except ValueError:
            print("Please enter integers.")
    elif choose == 3:
        try:
            size = int(input("SIZE NG BOX --> "))
            box(size)
        except ValueError:
            print("Please enter an integer.")
    elif choose == 4:
        try:
            number = int(input("Enter number: "))
            print(f"Factorial of {number} is {my_factorial(number)}")
        except ValueError:
            print("Please enter an integer.")
    else:
        print("Invalid choice. Please select 1-4.")
    input("\nPress Enter to continue...")

def f2_functions_demo():
    clear()
    print("=" * 50)
    print("   F2. FUNCTIONS EXPLAINED")
    print("=" * 50)
    print("DEFINITION:\n"
          "Functions accept parameters, execute a block of code, and\n"
          "optionally return a value. This demonstration walks\n"
          "through each function in the library and shows its\n"
          "source code, helping you understand how functions are\n"
          "defined, called, and how they use loops and return\n"
          "statements.")
    input("\nPress Enter to continue...")
    print("def taga_triangle(number):")
    print("    for x in range(number, 0, -1):")
    print("        for _ in range(1, x + 1):")
    print("            print('*', end=' ')")
    print("        print()")
    print()
    print("def sum_two(x, y):")
    print("    return x + y")
    print()
    print("def box(size):")
    print("    for x in range(size + 1):")
    print("        for y in range(size + 1):")
    print("            if y == 0 or x == 0 or y == size or x == size:")
    print("                print('*', end=' ')")
    print("            else:")
    print("                print(' ', end=' ')")
    print("        print()")
    print()
    print("def my_factorial(number):")
    print("    fact = 1")
    print("    for x in range(number, 0, -1):")
    print("        fact *= x")
    print("    return fact")
    input("\nPress Enter to continue...")

def g1_snake():
    clear()
    print("=" * 50)
    print("   G1. SNAKE GAME")
    print("=" * 50)
    print("DEFINITION:\n"
          "The Snake game is a classic arcade game where the player\n"
          "controls a growing snake that must eat food while\n"
          "avoiding collisions. This version uses the pygame library\n"
          "to render graphics, handle keyboard input, and manage\n"
          "game state, demonstrating how Python can be used to\n"
          "build interactive graphical applications.")
    input("\nPress Enter to continue...")
    try:
        import pygame
    except ImportError:
        print("pygame is not installed.")
        print("Install it with:  pip install pygame")
        input("\nPress Enter to continue...")
        return
    try:
        game_code = r'''
import random
import pygame

GAME_TITLE = "Snake"
CELL_SIZE = 25
GRID_WIDTH = 24
GRID_HEIGHT = 18
SPEED = 8
SPEED_INCREASE = 1
MAX_SPEED = 25
START_LENGTH = 3
POINTS_PER_FOOD = 1
GROW_PER_FOOD = 1
WALLS_KILL = False

BACKGROUND_COLOR = (190, 145, 160)
GRID_COLOR = (32, 38, 56)
SNAKE_COLOR = (90, 200, 120)
HEAD_COLOR = (50, 150, 80)
FOOD_COLOR = (235, 80, 80)
TEXT_COLOR = (240, 240, 240)

pygame.init()
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(GAME_TITLE)
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

def new_game():
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2
    snake = [(start_x - i, start_y) for i in range(START_LENGTH)]
    direction = (1, 0)
    food = place_food(snake)
    return snake, direction, food, 0, 0

def place_food(snake):
    while True:
        spot = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if spot not in snake:
            return spot

def draw_square(position, color):
    x, y = position
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, color, rect, border_radius=5)

def draw_text(text, y):
    image = font.render(text, True, TEXT_COLOR)
    screen.blit(image, (WIDTH // 2 - image.get_width() // 2, y))

def draw_game(snake, food, score):
    screen.fill(BACKGROUND_COLOR)
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))
    draw_square(food, FOOD_COLOR)
    for part in snake[1:]:
        draw_square(part, SNAKE_COLOR)
    draw_square(snake[0], HEAD_COLOR)
    draw_text("Score: " + str(score), 10)

snake, direction, food, score, grow = new_game()
current_speed = SPEED
game_over = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_a:
                    snake, direction, food, score, grow = new_game()
                    current_speed = SPEED
                    game_over = False
                elif event.key == pygame.K_q:
                    running = False
            elif event.key in (pygame.K_UP, pygame.K_r) and direction != (0, 1):
                direction = (0, -1)
            elif event.key in (pygame.K_DOWN, pygame.K_f) and direction != (0, -1):
                direction = (0, 1)
            elif event.key in (pygame.K_LEFT, pygame.K_d) and direction != (1, 0):
                direction = (-1, 0)
            elif event.key in (pygame.K_RIGHT, pygame.K_g) and direction != (-1, 0):
                direction = (1, 0)

    if not game_over:
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])
        if WALLS_KILL:
            if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
                new_head[1] < 0 or new_head[1] >= GRID_HEIGHT):
                game_over = True
        else:
            new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)
        if new_head in snake:
            game_over = True
        if not game_over:
            snake.insert(0, new_head)
            if new_head == food:
                score += POINTS_PER_FOOD
                grow += GROW_PER_FOOD
                food = place_food(snake)
                current_speed = min(current_speed + SPEED_INCREASE, MAX_SPEED)
            if grow > 0:
                grow -= 1
            else:
                snake.pop()

    draw_game(snake, food, score)
    if game_over:
        draw_text("GAME OVER", HEIGHT // 2 - 40)
        draw_text("Score: " + str(score) + "   A = play again   Q = quit", HEIGHT // 2)
    pygame.display.flip()
    clock.tick(current_speed)

pygame.quit()
'''
        exec(compile(game_code, "<snake_game>", "exec"), {"__name__": "__snake__"})
    except Exception as e:
        print(f"Snake game error ({type(e).__name__}): {e}")
    input("\nPress Enter to continue...")

def g2_run_user_program():
    clear()
    print("=" * 50)
    print("   G2. RUN YOUR OWN PROGRAM")
    print("=" * 50)
    print("DEFINITION:\n"
          "This option lets you write and execute your own Python\n"
          "code directly within the program. It uses exec() and\n"
          "compile() to run the code you type, demonstrating how\n"
          "Python can dynamically execute code strings. Use this to\n"
          "experiment with any Python concepts you have learned.")
    input("\nPress Enter to continue...")
    clear()
    print("Type your Python code. Enter an EMPTY line TWICE to execute, 'back' to return.")
    lines = []
    while True:
        try:
            line = input(">>> ")
        except EOFError:
            break
        if line.strip().lower() == "back":
            return
        if line == "":
            if len(lines) > 0 and lines[-1] == "":
                break
        lines.append(line)
    while len(lines) > 0 and lines[-1] == "":
        lines.pop()
    code = ""
    for ln in lines:
        code = code + ln + "\n"
    if not code.strip():
        print("No code entered.")
        input("\nPress Enter to continue...")
        return
    print("\n--- OUTPUT ---")
    try:
        exec(compile(code, "<user_program>", "exec"), {"__name__": "__user__"})
    except SyntaxError as e:
        print(f"SyntaxError: {e}")
    except NameError as e:
        print(f"NameError: {e}")
    except TypeError as e:
        print(f"TypeError: {e}")
    except Exception as e:
        print(f"Error ({type(e).__name__}): {e}")
    print("--- END OUTPUT ---")
    input("\nPress Enter to continue...")

def g3_command_reference():
    clear()
    print("=" * 55)
    print("   G3. PYTHON COMMAND REFERENCE")
    print("=" * 55)
    print("DEFINITION:\n"
          "This reference guide summarizes the Python commands used\n"
          "throughout this program, from basic print() and input()\n"
          "to loops, functions, error handling, and modules. Use it\n"
          "as a quick lookup while exploring the activities.")
    input("\nPress Enter to continue...")
    print("print() / input() / f-strings")
    print("int(), float(), eval()")
    print("type() and .__name__")
    print("String methods: strip, lower, capitalize, replace, slicing")
    print("List methods: append, insert, pop, remove, reverse")
    print("len(), range(), enumerate()")
    print("Math: +, -, *, /, //, %, **")
    print("if, and, or, not")
    print("for, while, break, continue")
    print("def, return")
    print("try, except")
    print("import os, getpass, pygame")
    print("os.system(), clear()")
    print("exec(), compile()")
    input("\nPress Enter to continue...")

def menu_a():
    while True:
        clear()
        print("=" * 50)
        print("   A. BASICS & STRINGS")
        print("=" * 50)
        print("1. Hello World")
        print("2. Data Types")
        print("3. Escape Sequences")
        print("4. eval() & type()")
        print("5. String Concatenation")
        print("6. ASCII Art")
        print("0.  Back")
        choice = input("\nChoose: ").strip()
        if choice == "1": a1_hello()
        elif choice == "2": a2_datatypes()
        elif choice == "3": a3_escape()
        elif choice == "4": a4_eval_type()
        elif choice == "5": a5_strings()
        elif choice == "6": a6_ascii()
        elif choice == "0": break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

def menu_b():
    while True:
        clear()
        print("=" * 50)
        print("   B. OPERATORS")
        print("=" * 50)
        print("1. Arithmetic Operators")
        print("2. Compound Assignment")
        print("3. Relational Operators")
        print("4. Logical Operators")
        print("5. Money Breakdown")
        print("0.  Back")
        choice = input("\nChoose: ").strip()
        if choice == "1": b1_arithmetic()
        elif choice == "2": b2_assignment()
        elif choice == "3": b3_relational()
        elif choice == "4": b4_logical()
        elif choice == "5": b5_money()
        elif choice == "0": break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

def menu_c():
    while True:
        clear()
        print("=" * 50)
        print("   C. CONDITIONALS")
        print("=" * 50)
        print("1. if / else")
        print("2. if / else + getpass")
        print("3. if / elif / else")
        print("4. Nested Conditionals")
        print("0.  Back")
        choice = input("\nChoose: ").strip()
        if choice == "1": c1_if_else()
        elif choice == "2": c2_getpass()
        elif choice == "3": c3_if_elif()
        elif choice == "4": c4_nested()
        elif choice == "0": break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

def menu_d():
    while True:
        clear()
        print("=" * 50)
        print("   D. LOOPS")
        print("=" * 50)
        print("1. for loop (basic)")
        print("2. for + range(start, stop)")
        print("3. for + range(step)")
        print("4. Nested for")
        print("5. Nested loops - Patterns")
        print("6. while with flag")
        print("7. while + break/continue")
        print("0.  Back")
        choice = input("\nChoose: ").strip()
        if choice == "1": d1_for_basic()
        elif choice == "2": d2_for_range()
        elif choice == "3": d3_for_step()
        elif choice == "4": d4_nested_for()
        elif choice == "5": d5_patterns()
        elif choice == "6": d6_while_flag()
        elif choice == "7": d7_while_break()
        elif choice == "0": break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

def menu_e():
    while True:
        clear()
        print("=" * 50)
        print("   E. LISTS")
        print("=" * 50)
        print("1. List Basics")
        print("2. List Categorization")
        print("3. Jeepney Manager")
        print("0.  Back")
        choice = input("\nChoose: ").strip()
        if choice == "1": e1_list_basics()
        elif choice == "2": e2_list_categories()
        elif choice == "3": e3_jeepney()
        elif choice == "0": break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

def menu_f():
    while True:
        clear()
        print("=" * 50)
        print("   F. FUNCTIONS")
        print("=" * 50)
        print("1. Function Library")
        print("2. Functions Explained")
        print("0.  Back")
        choice = input("\nChoose: ").strip()
        if choice == "1": f1_function_library()
        elif choice == "2": f2_functions_demo()
        elif choice == "0": break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

def menu_g():
    while True:
        clear()
        print("=" * 50)
        print("   G. GAME & OTHER")
        print("=" * 50)
        print("1. Snake Game")
        print("2. Run Your Own Program")
        print("3. Python Command Reference")
        print("0.  Back")
        choice = input("\nChoose: ").strip()
        if choice == "1": g1_snake()
        elif choice == "2": g2_run_user_program()
        elif choice == "3": g3_command_reference()
        elif choice == "0": break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

def main_menu():
    while True:
        clear()
        print("=" * 55)
        print("      DAVID'S PYTHON LEARNING PROGRAM - ITCS102")
        print("=" * 55)
        print("A. Basics & Strings")
        print("B. Operators")
        print("C. Conditionals")
        print("D. Loops")
        print("E. Lists")
        print("F. Functions")
        print("G. Game & Other")
        print("0. Exit")
        print("=" * 55)
        try:
            choice = input("Enter your choice: ").strip().upper()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if choice == "A": menu_a()
        elif choice == "B": menu_b()
        elif choice == "C": menu_c()
        elif choice == "D": menu_d()
        elif choice == "E": menu_e()
        elif choice == "F": menu_f()
        elif choice == "G": menu_g()
        elif choice == "0":
            clear()
            print("\nThank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice.")
            input("Press Enter to continue...")

if welcome_menu() == True:
    main_menu()