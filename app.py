def main() -> None:
    while True:
        print("\nPython CLI Tracker")
        print("1. Add Item")
        print("2. List Items")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            item = input("Enter an item: ").strip()
            print(f"added: {item}")
        elif choice == '2':
            print("No items yet.")
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
