from tracker import add_item, list_items, mark_item_complete
from utils import show_menu, get_choice
from storage import get_items

def main() -> None:
    items = get_items()

    while True:
        show_menu()
        choice = get_choice()

        if choice == '1':
            add_item(items)
        elif choice == '2':
            list_items(items)
        elif choice == '3':
            mark_item_complete(items)
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
