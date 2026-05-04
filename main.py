import sqlite3


def create_database():
    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS shipments (
            shipment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_number TEXT,
            sender_name TEXT,
            receiver_name TEXT,
            item_description TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


def main():
    create_database()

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