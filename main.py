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


def add_shipment():
    order_number = input("Enter order number: ")
    sender_name = input("Enter sender name: ")
    receiver_name = input("Enter receiver name: ")
    item_description = input("Enter item description: ")

    status = "In Transit"

    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO shipments 
        (order_number, sender_name, receiver_name, item_description, status)
        VALUES (?, ?, ?, ?, ?)
    """, (order_number, sender_name, receiver_name, item_description, status))

    conn.commit()
    conn.close()

    print("Shipment added successfully!")


def view_shipments():
    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM shipments")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No shipments found.")
    else:
        print("\n--- Shipment Records ---")
        for row in rows:
            print(
                f"ID: {row[0]} | "
                f"Order: {row[1]} | "
                f"Sender: {row[2]} | "
                f"Receiver: {row[3]} | "
                f"Item: {row[4]} | "
                f"Status: {row[5]}"
            )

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
            add_shipment()
        elif choice == "2":
            view_shipments()
        elif choice == "3":
            print("Update shipment status selected")
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()