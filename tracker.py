from database import create_table, add_item, get_items, delete_item
from reminder import check_expiry

def main():
    create_table()
    while True:
        print("\n--- Food Expiry Tracker ---")
        print("1. Add Food Item")
        print("2. View Food Items")
        print("3. Check Expiry")
        print("4. Delete Item")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == '1':
            name = input("Enter food name: ")
            try:
                quantity = int(input("Enter quantity: "))
            except ValueError:
                print("Invalid quantity!")
                continue
            expiry_date = input("Enter expiry date (YYYY-MM-DD): ")
            add_item(name, quantity, expiry_date)
            print(f"Added {name} to tracker.")

        elif choice == '2':
            items = get_items()
            if not items:
                print("No items in tracker.")
            else:
                print("\nTracked Items:")
                for item in items:
                    print(f"{item[0]}. {item[1]} (x{item[2]}) - Expires on {item[3]}")

        elif choice == '3':
            check_expiry()

        elif choice == '4':
            item_id = input("Enter the ID of the item to delete: ")
            delete_item(item_id)
            print("Item deleted.")

        elif choice == '5':
            print("Exiting tracker. Stay organized!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
