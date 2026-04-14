while True:
    # Step 1: Input length and breadth
    l = float(input("Enter the length: "))
    b = float(input("Enter the breadth: "))

    # Step 2: Calculate area
    area = l * b
    print("Area of rectangle:", area)

    # Step 3: Ask if user wants to calculate again
    again = input("Do you want to calculate again? (yes/no): ").lower()

    # Step 4: Exit if user types anything other than "yes"
    if again != "yes":
        print("Thanks for using the calculator!")
        break