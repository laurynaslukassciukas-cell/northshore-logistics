def main():
    while True:
        print("\n--- Northshore System ---")
        print("1. Add record")
        print("2. View records")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Add record selected")
        elif choice == "2":
            print("View records selected")
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again")


if __name__ == "__main__":
    main()