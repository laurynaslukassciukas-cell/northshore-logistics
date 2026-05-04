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

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            inventory_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT,
            warehouse_location TEXT,
            quantity INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            vehicle_id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_name TEXT,
            capacity INTEGER,
            availability TEXT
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


def update_shipment_status():
    shipment_id = input("Enter shipment ID to update: ")

    print("Choose new status:")
    print("1. In Transit")
    print("2. Delivered")
    print("3. Delayed")
    print("4. Returned")

    status_choice = input("Choose status: ")

    if status_choice == "1":
        new_status = "In Transit"
    elif status_choice == "2":
        new_status = "Delivered"
    elif status_choice == "3":
        new_status = "Delayed"
    elif status_choice == "4":
        new_status = "Returned"
    else:
        print("Invalid status choice.")
        return

    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE shipments SET status = ? WHERE shipment_id = ?",
        (new_status, shipment_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        print("No shipment found with that ID.")
    else:
        print("Shipment status updated successfully!")

    conn.close()


def shipment_status_report():
    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM shipments
        GROUP BY status
    """)

    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No shipment data available for report.")
    else:
        print("\n--- Shipment Status Report ---")
        for row in rows:
            print(f"{row[0]}: {row[1]} shipment(s)")

    conn.close()


def add_inventory_item():
    item_name = input("Enter item name: ")
    warehouse_location = input("Enter warehouse location: ")

    while True:
        quantity = input("Enter quantity: ")
        if quantity.isdigit():
            quantity = int(quantity)
            break
        else:
            print("Please enter a valid number.")

    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO inventory (item_name, warehouse_location, quantity)
        VALUES (?, ?, ?)
    """, (item_name, warehouse_location, quantity))

    conn.commit()
    conn.close()

    print("Inventory item added successfully!")


def view_inventory():
    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM inventory")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No inventory records found.")
    else:
        print("\n--- Inventory Records ---")
        for row in rows:
            print(
                f"ID: {row[0]} | "
                f"Item: {row[1]} | "
                f"Warehouse: {row[2]} | "
                f"Quantity: {row[3]}"
            )

    conn.close()


def add_vehicle():
    vehicle_name = input("Enter vehicle name: ")

    while True:
        capacity = input("Enter capacity: ")
        if capacity.isdigit():
            capacity = int(capacity)
            break
        else:
            print("Enter a valid number.")

    availability = input("Enter availability (Available / Unavailable): ")

    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vehicles (vehicle_name, capacity, availability)
        VALUES (?, ?, ?)
    """, (vehicle_name, capacity, availability))

    conn.commit()
    conn.close()

    print("Vehicle added successfully!")


def view_vehicles():
    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vehicles")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No vehicles found.")
    else:
        print("\n--- Vehicles ---")
        for row in rows:
            print(
                f"ID: {row[0]} | "
                f"Name: {row[1]} | "
                f"Capacity: {row[2]} | "
                f"Availability: {row[3]}"
            )

    conn.close()


def main():
    create_database()

    while True:
        print("\n--- Northshore Logistics System ---")
        print("1. Add shipment")
        print("2. View shipments")
        print("3. Update shipment status")
        print("4. Shipment status report")
        print("5. Add inventory item")
        print("6. View inventory")
        print("7. Add vehicle")
        print("8. View vehicles")
        print("9. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_shipment()
        elif choice == "2":
            view_shipments()
        elif choice == "3":
            update_shipment_status()
        elif choice == "4":
            shipment_status_report()
        elif choice == "5":
            add_inventory_item()
        elif choice == "6":
            view_inventory()
        elif choice == "7":
            add_vehicle()
        elif choice == "8":
            view_vehicles()
        elif choice == "9":
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()