# This Cafe module would need to have 'Drink' objects and we could have a 'CafeStatus' object (likley modified in the algorithm.py 
# file) and it would HAVE 'Drink' objects.

class Drink:
    def __init__(self, name:str, price:float, temperature, times_sold:int, quantity:int):
        self._name = name   # Important and something that we don't want to be changed, so I use a dunder 
                            # method.
        self.price = price 
        self.temperature = temperature
        self.quantity = quantity
        self.times_sold = times_sold

    @property
    def name(self):
        """Returns the name of the 'Drink' object."""
        return self._name
    
    @property
    def price(self):
        """Returns the price of the 'Drink' object."""
        return self._price
    
    @price.setter
    def price(self, value):
        if type(value) != float or type(value) != int: # Error handling with the type. Copied from my previous assignment.
            raise TypeError("value must be either an integer or a float.")
        elif value > 0:
            self._price = round(float(value), 2)
        else:
            raise ValueError("Price must be greater than $0.00 (you cannot have a drink with a negative price).")

class CafeStatus:
    def __init__(self, money:float, reputation:float, employees:int, inventory:list):
        self.money = money
        self._reputation = reputation or 0.1
        self.employees = employees
        self.inventory = inventory
        
    @property
    def reputation(self):
        return self._reputation
    
    @reputation.setter
    def reputation(self, value):
        if type(value) != float or type(value) != int:
            raise TypeError("Value must be either an integer or a float.")
        elif 5.0 >= value >= 0.1:
            self._reputation = round(float(value), 1)
        elif value > 5.0:
            self._reputation = 5.0
        else:
            raise ValueError("Reputation level must be greater than or equal to 0.1")
        