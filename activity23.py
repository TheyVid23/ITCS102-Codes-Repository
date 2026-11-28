shonen = []
korean = []
isekai = []
adventure = []
fantasy = []

while True:
    ans = input("Do you watch or read any anime? yes/no ---> ").lower()

    if ans != "yes":
        print("Goodbye!")
        break

    print("\nWhat kind of anime do you watch or read?")
    print("1. Shonen")
    print("2. Korean")
    print("3. Isekai")
    print("4. Adventure")
    print("5. Fantasy")

    choice = input("Input > ")

    if choice == "1":
        print("\n--- Shonen ---")
        title = input("Please input the title of the ANIME ---> ").capitalize()
        if title in shonen:
            print(f"'{title}' is already in your Shonen list.")
        else:
            shonen.append(title)
            print(f"Added! Current Shonen list: {shonen}")

        con = input("\nDo you wish to continue? yes/no ---> ").lower()
        if con == "yes":
            continue

        delete_prompt = input("Do you want to delete an anime title? yes/no ---> ").lower()
        if delete_prompt == "yes":
            number = input("Enter the anime title you want to delete: ").capitalize()
            if number in shonen:
                shonen.remove(number)
                print(f"Deleted! Current Shonen list: {shonen}")
            else:
                print(f"'{number}' was not found in the Shonen list.")

    elif choice == "2":
        print("\n--- Korean ---")
        title = input("Please input the title of the ANIME ---> ").capitalize()
        if title in korean:
            print(f"'{title}' is already in your Korean list.")
        else:
            korean.append(title)
            print(f"Added! Current Korean list: {korean}")

        con = input("\nDo you wish to continue? yes/no ---> ").lower()
        if con == "yes":
            continue

        delete_prompt = input("Do you want to delete an anime title? yes/no ---> ").lower()
        if delete_prompt == "yes":
            number = input("Enter the anime title you want to delete: ").capitalize()
            if number in korean:
                korean.remove(number)
                print(f"Deleted! Current Korean list: {korean}")
            else:
                print(f"'{number}' was not found in the Korean list.")

    elif choice == "3":
        print("\n--- Isekai ---")
        title = input("Please input the title of the ANIME ---> ").capitalize()
        if title in isekai:
            print(f"'{title}' is already in your Isekai list.")
        else:
            isekai.append(title)
            print(f"Added! Current Isekai list: {isekai}")

        con = input("\nDo you wish to continue? yes/no ---> ").lower()
        if con == "yes":
            continue

        delete_prompt = input("Do you want to delete an anime title? yes/no ---> ").lower()
        if delete_prompt == "yes":
            number = input("Enter the anime title you want to delete: ").capitalize()
            if number in isekai:
                isekai.remove(number)
                print(f"Deleted! Current Isekai list: {isekai}")
            else:
                print(f"'{number}' was not found in the Isekai list.")

    elif choice == "4":
        print("\n--- Adventure ---")
        title = input("Please input the title of the ANIME ---> ").capitalize()
        if title in adventure:
            print(f"'{title}' is already in your Adventure list.")
        else:
            adventure.append(title)
            print(f"Added! Current Adventure list: {adventure}")

        con = input("\nDo you wish to continue? yes/no ---> ").lower()
        if con == "yes":
            continue

        delete_prompt = input("Do you want to delete an anime title? yes/no ---> ").lower()
        if delete_prompt == "yes":
            number = input("Enter the anime title you want to delete: ").capitalize()
            if number in adventure:
                adventure.remove(number)
                print(f"Deleted! Current Adventure list: {adventure}")
            else:
                print(f"'{number}' was not found in the Adventure list.")

    elif choice == "5":
        print("\n--- Fantasy ---")
        title = input("Please input the title of the ANIME ---> ").capitalize()
        if title in fantasy:
            print(f"'{title}' is already in your Fantasy list.")
        else:
            fantasy.append(title)
            print(f"Added! Current Fantasy list: {fantasy}")

        con = input("\nDo you wish to continue? yes/no ---> ").lower()
        if con == "yes":
            continue

        delete_prompt = input("Do you want to delete an anime title? yes/no ---> ").lower()
        if delete_prompt == "yes":
            number = input("Enter the anime title you want to delete: ").capitalize()
            if number in fantasy:
                fantasy.remove(number)
                print(f"Deleted! Current Fantasy list: {fantasy}")
            else:
                print(f"'{number}' was not found in the Fantasy list.")

    else:
        print("INVALID choice. Please select a number from 1 to 5.")
        
