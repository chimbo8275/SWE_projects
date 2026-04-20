def add_item(items):
    item = input("Enter item to add: ").strip()
    if item:
        items.append(item)
        print(f"Added: {item}")
    else:
        print("No item entered.")

def list_items(items):
    if items:
        print("Items:")
        for idx, item in enumerate(items, 1):
            print(f"{idx}. {item}")
    else:
        print("No items to display.")

