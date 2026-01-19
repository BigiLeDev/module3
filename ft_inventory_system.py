import sys


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("No arguments provided!")

    inventory = {}
    error = 0
    try:
        for argv in sys.argv[1:]:
            item = argv.split(':')
            if len(item) == 2:
                if item[0] not in inventory:
                    inventory[item[0]] = int(item[1])
                else:
                    inventory[item[0]] += int(item[1])
            else:
                error = 1
                raise Exception("Wrong item format")
    except Exception as e:
        error = 1
        print(f"Error: {e}")

    if error == 0:
        print("=== Inventory System Analysis ===")
        total_items = sum(inventory.values())
        print(f"Total items in inventory: {total_items}")
        print(f"Unique item types: {len(inventory.keys())}")

        print("\n=== Current Inventory ===")
        sorted_inv = dict(sorted(inventory.items(),
                                 key=lambda item: item[1], reverse=True))
        for item in sorted_inv:
            print(f"{item}: {inventory.get(item)} units "
                  f"({(inventory.get(item) / total_items) * 100:.1f}%)")

        print("\n=== Inventory Statistics ===")
        max_item = None
        max_item_count = 0
        min_item = None
        min_item_count = None
        for item in inventory:
            if inventory.get(item) > max_item_count:
                max_item = item
                max_item_count = inventory.get(item)
            if min_item_count is None:
                min_item = item
                min_item_count = inventory.get(item)
            if inventory.get(item) < min_item_count:
                min_item = item
        print(f"Most abundant: {max_item} ({max_item_count} units)")
        print(f"Least abundant: {min_item} ({min_item_count} units)")

        print("\n=== Item Categories ===")
        moderate_items = {name: value for name, value in
                          inventory.items() if value >= 5}
        scarce_items = {name: value for name, value in
                        inventory.items() if value < 5}
        print(f"Moderate: {moderate_items}")
        print(f"Scarce: {scarce_items}")

        print("\n=== Management Suggestions ===")
        restock = [name for name, value in inventory.items() if value == 1]
        if len(restock) > 0:
            print(f"Restock needed: {restock}")
        else:
            print("No restock needed")

        print("\n=== Dictionary Properties Demo ===")
        inv_keys = [name for name in inventory.keys()]
        inv_val = [val for val in inventory.values()]
        print(f"Dictionary keys: {inv_keys}")
        print(f"Dictionary values: {inv_val}")
        lookup = True if inventory.get("sword") else False
        print(f"Sample lookup - 'sword' in inventory: {lookup}")
