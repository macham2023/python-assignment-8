"""
TASK: Create a ShoppingCart class.

Requirements:
1. Store cart items in a dictionary (item → quantity).
2. Provide a method to add items.
3. Provide a method to remove items.
4. Provide a method to clear the cart.
5. Provide a method to calculate total price (with price list).

Example Usage:
    prices = {"Shirt": 5000, "Shoes": 12000}
    cart = ShoppingCart(prices)
    cart.add_item("Shirt", 2)
    print(cart.calculate_total())  # 10000
    cart.remove_item("Shirt", 1)
    print(cart.calculate_total())  # 5000
"""
class ShoppingCart:

    def __init__(self):
        self.store = {}

    def add_item(self,item,quantity):
        if item not in self.store:
            self.store[item] = quantity
        else:
            self.store[item] += quantity

    def remove_item(self,item,quantity):
        if item not in self.store:
            print(f"{item} not found")
        else:
            self.store[item] -= quantity
    def clear(self):
        self.store.clear()

    def calculate_price(self,price):
        total_price = 0
        for item,quantity in self.store.items():
            if item not in price:
                print(f"{item} does not exist")
            else:
                total_price += price[item] * quantity
        return total_price
    
price_list = {"phone":500,"earpod":900}
cart = ShoppingCart()
cart.add_item("earpod",8)
print(cart.calculate_price(price_list))


