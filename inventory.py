"""
TASK: Create an Inventory class.

Requirements:
1. Store items in a dictionary (item_name → quantity).
2. Provide a method to add items (with quantity).
3. Provide a method to remove items (only if available).
4. Provide a method to update stock levels.
5. Provide a method to display all inventory items.

Example Usage:
    treasure_store = Inventory()
    favour_store = Inventory()

    treasure_store.add_item("Apples", 50)
    treasure_store.add_item("Bananas", 30)
    treasure_store.remove_item("Apples", 10)
    print(treasure_store.show_inventory())  # {"Apples": 40, "Bananas": 30}

    favour_store.add_item("Milk", 50)
    favour_store.add_item("Garri", 30)
    favour_store.remove_item("Milk", 40)
    print(treasure_store.show_inventory())  # {"Milk": 10, "Garri": 30}
"""
class Inventory:
    def __init__(self):
        self.store = {}

    def add_item(self,name,quantity):
        if name in self.store:
            print(f"{name} alredy exist")
        else:
            self.store[name] = quantity
            return self.store
        
    def remove_item(self,name,quantity):
        if name in self.store:
            if self.store[name] >= quantity:
                self.store[name] -= quantity
                if self.store[name] == 0:
                    del self.store[name]
            else:
                print("Greater than the original quantity")
        else:
            print(f"{name} does not exist")

    def update_item(self,name,quantity):
        if name in self.store:
            if quantity < 0:
                print("Quantity cannot be negative")
            else:
                self.store[name] = quantity

    def display_inventory(self):
        return self.store






favour = Inventory()
print(favour.add_item("apple",6))
print(favour.add_item("orange",4))
favour.remove_item("apple",8)
print(favour.display_inventory())

    
