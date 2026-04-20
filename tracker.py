from storage import save_items

def add_item(items):
   item_name = input("Enter item name: ").strip()

   if not item_name:
       print("Item name cannot be empty.")
       return

   item = {"name": item_name,
           "status" : "open",
    }

   items.append(item)
   save_items(items)
   print(f"Added item: {item_name}")


def list_items(items):
    if not items:
        print("No items to display.")
    else:
        print("\nItems:")
        for index, item in enumerate(items, start=1):
            print(f"{index}.{item['name']} [{item['status']}]")

def mark_item_complete(items):
    if not items:
        print("No items to mark as complete.")
        return

    list_items(items)
    try:
        choice = int(input("Enter the number of the item to mark as complete: ").strip())
        if 1 <= choice <= len(items):
            items[choice - 1]['status'] = 'complete'
            save_items(items)
            print(f"Marked item '{items[choice - 1]['name']}' as complete.")
        else:
            print("Invalid item number.")
    except ValueError:
        print("Please enter a valid number.")

