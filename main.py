from patterns import pyramid, inverted_pyramid, right_triangle, square


def menu():
    print("\n===== Number Pattern Generator =====")
    print("1. Pyramid")
    print("2. Inverted Pyramid")
    print("3. Right Triangle")
    print("4. Square")
    print("5. Exit")


while True:
    menu()
    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Exiting... Thank you!")
        break

    n = int(input("Enter number of rows: "))

    if choice == 1:
        pyramid(n)
    elif choice == 2:
        inverted_pyramid(n)
    elif choice == 3:
        right_triangle(n)
    elif choice == 4:
        square(n)
    else:
        print("Invalid choice!")
