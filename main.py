def main():
    while True:
        print("\n--- Northshore Logistics System ---")
        print("1. Add shipment")
        print("2. View shipments")
        print("3. Update shipment status")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Add shipment selected")
        elif choice == "2":
            print("View shipments selected")
        elif choice == "3":
            print("Update shipment status selected")
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()