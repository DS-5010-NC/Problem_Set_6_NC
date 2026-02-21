class Order:
    '''
    Purpose: This function is designed to use a single class and dunder methods like __str__, __gt__ and __len__. 
    Purpuse is to track amounts and number of items and to see how two or more orders compare. 

    Paramaters: Parameters are amounts and number of items 
    
    Return: This function returns the amounts and number of items
    
    '''
    def __init__(self, amounts, numberOfItems):
        self.amounts = amounts
        self.numberOfItems = numberOfItems

    def __str__(self):
        return f"The order amounts to ${self.amounts} and consists of {self.numberOfItems} items"

    def __gt__(self, other): 
        return self.amounts > other.amounts

    def __len__(self): 
        return self.numberOfItems
        
order1 = Order(100, 5)
order2 = Order(120, 2)

print(dir(order1))
print(order1)
print(order1 > order2) 
print("Length of order 1:", len(order1))
        