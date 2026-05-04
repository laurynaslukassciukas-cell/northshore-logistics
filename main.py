import sqlite3


def create_database():
    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER
        )
    """)

    conn.commit()
    conn.close()


def add_record():
    name = input("Enter name: ")

    while True:
        age = input("Enter age: ")
        if age.isdigit():
            age = int(age)
            break
        else:
            print("Please enter a valid number for age.")

    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO records (name, age) VALUES (?, ?)",
        (name, age)
    )

    conn.commit()
    conn.close()

    print("Record added successfully!")


def view_records():
    conn = sqlite3.connect("northshore.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No records found.")
    else:
        print("\n--- Records ---")
        print("-" * 30)
        for row in rows:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]}")

    conn.close()


def main():
    create_database()

    while True:
        print("\n--- Northshore System ---")
        print("1. Add record")
        print("2. View records")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_record()
        elif choice == "2":
            view_records()
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again")


if __name__ == "__main__":
    main()