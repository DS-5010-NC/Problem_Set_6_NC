
class Store(): 
    '''
    Purpose: 
        The purpose of this function is to demonstrate how sub methods in a class can be used with objects to manipulate numbers 
        or manipulate attributes in general. 
        
    Paramaters: 
        Are name, price and quantity of the items. 
    Return: 
        Returns include print statements that detail an item is not sold in a store and if there is not enough of a quantity left to sell.
        Also returns include the balance attribute_amount attribute throughout the program and at the end the inventory is returned as well.   
        

    '''
    def __init__(self):
        self.items = {"apple": {"quantity": 0, "price": 2},
                      "banana": {"quantity": 0, "price": 1}
                      }
        self.balance_amount = 0
        
    def add_item(self, name, price, quantity):
        if name not in self.items: 
            print(f"{name}is not sold in this store, only apples and bananas")
            return 
    
        self.items[name]["quantity"] += quantity 
        
        self.balance_amount += self.items[name]["price"] * quantity 
        
        return self.balance_amount
        
        
    def sell_item(self, name, price, quantity): 
        
        if name not in self.items: 
            print(f"{name} is not sold, so you can't remove it")
            return 
        
        if self.items[name]["quantity"] < quantity: 
            print(f"There is not enough quantity of {name} to sell") 
            return 

        self.items[name]["quantity"] -= quantity 

        self.balance_amount += self.items[name]["price"] * quantity 
        
        return self.balance_amount 

    def balance(self): 
        return self.balance_amount
        
    def inventory(self): 
        return {'apple': self.items["apple"]["quantity"], 
                "banana": self.items["banana"]["quantity"]
                }
        
        
store = Store()
store.add_item("apple", price=2, quantity=10)
store.add_item("banana", price=1, quantity=5)
store.add_item("pear", price=3, quantity=2)

store.sell_item("apple", price=2, quantity=3)
store.sell_item("banana", price=1, quantity=7)

print(f"Balance: ${store.balance()}")
print(f"Inventory: {store.inventory()}")
