# Askes for the users name
name = input("Please enter your name: ").strip().title()

#welcomes the user
print(f"\nWelcome, {name}! Let's draw some shapes.")

#list the available shapes
print("\n--- Shape Menu ---")
print("1. Left Triangle")
print("2. Right Triangle")
print("3. Inverted Left Triangle")
print("4. Inverted Right Triangle")
print("5. Pascal's Left Triangle")
print("6. Pascal's Right Triangle")
print("7. Diamond")
print("8. Pyramid")
print("9. Double Pyramid")
print("10. Inverted Pyramid")
print("11. Inverted Double Pyramid")
print("12. Hour Glass")


#Prompts the user to chose from the shapes available
choice = input("\nEnter the number of the shape you want (1-12): ").strip()

# Check if they entered a valid number
if choice.isdigit() and 1 <= int(choice) <= 12:
    choice = int(choice)
    
    # 5. Prompt for the number of rows
    n = int(input("Enter the number of rows: "))
    print(f"\nHere is your shape, {name}:\n")
    
    # 6. Print the corresponding shape
    if choice == 1:
        # Left Triangle
        for i in range(1, n + 1):
            print("*" * i)
            
    elif choice == 2:
        # Right Triangle
        for i in range(1, n + 1):
            print(" " * (n - i) + "*" * i)
            
    elif choice == 3:
        # Inverted Left Triangle
        for i in range(n, 0, -1):
            print("*" * i)
            
    elif choice == 4:
        # Inverted Right Triangle
        for i in range(n, 0, -1):
            print(" " * (n - i) + "*" * i)
            
    elif choice == 5:
        # Pascal's Left Triangle
        for i in range(1, n + 1):
            print("*" * i)
        for i in range(n - 1, 0, -1):
            print("*" * i)
            
    elif choice == 6:
        # Pascal's Right Triangle
        for i in range(1, n + 1):
            print(" " * (n - i) + "*" * i)
        for i in range(n - 1, 0, -1):
            print(" " * (n - i) + "*" * i)
            
    elif choice == 7:
        # Diamond
        for i in range(1, n + 1):
            print(" " * (n - i) + "* " * i)
        for i in range(n - 1, 0, -1):
            print(" " * (n - i) + "* " * i)
            
    elif choice == 8:
        # Pyramid
        for i in range(1, n + 1):
            print(" " * (n - i) + "* " * i)
            
    elif choice == 9:
        # Double Pyramid (Stacked)
        for _ in range(2):
            for i in range(1, n + 1):
                print(" " * (n - i) + "* " * i)
                
    elif choice == 10:
        # Inverted Pyramid
        for i in range(n, 0, -1):
            print(" " * (n - i) + "* " * i)
            
    elif choice == 11:
        # Inverted Double Pyramid (Stacked)
        for _ in range(2):
            for i in range(n, 0, -1):
                print(" " * (n - i) + "* " * i)
                
    elif choice == 12:
        # Hour Glass
        for i in range(n, 0, -1):
            print(" " * (n - i) + "* " * i)
        for i in range(2, n + 1): # Start at 2 so we don't repeat the middle tip
            print(" " * (n - i) + "* " * i)

else:
    print("Invalid choice. Please run the program again and enter a number between 1 and 12.")
