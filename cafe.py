# This Cafe module would need to have 'Drink' objects and we could have a 'CafeStatus' object (likley modified in the algorithm.py 
# file) and it would HAVE 'Drink' objects.

class Drink:
    def __init__(self, name:str, price:float, temperature, times_sold:int, quantity:int, stock:int = 0):
        self._name = name   # Important and something that we don't want to be changed.
        self.price = price 
        self.temperature = temperature
        self._stock = stock
        self.times_sold = times_sold
        self.quantity = quantity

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
        # if type(value) != float and type(value) != int: # Error handling with the type. Copied from my previous assignment.
        #     raise TypeError("value must be either an integer or a float.")
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Value must be either an integer or a float.")
        elif value > 0:
            self._price = round(float(value), 2)
        else:
            raise ValueError("Price must be greater than $0.00 (you cannot have a drink with a negative price).")
        
    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Value must be an integer.")
        elif value >= 0:
            self._stock = value
        else:
            raise ValueError("Stock amount must be greater than or equal to 0 (you cannot have half of a Drink in stock or a negative amount of a Drink in stock).")        


class CafeStatus:
    def __init__(self, money:float, inventory:list, employees:int = 0, reputation:float = 0.1):
        self.money = money
        self._reputation = reputation
        self.employees = employees
        self.inventory = {drink.name: drink for drink in inventory} # Uses 'drink' as an iterator to go 
                                                                    # through the inventory of 'Drink' objects.
    @property
    def reputation(self):
        return self._reputation
    
    @reputation.setter
    def reputation(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Value must be either an integer or a float.")
        elif 5.0 >= value >= 0.1:
            self._reputation = round(float(value), 1)
        elif value > 5.0:
            self._reputation = 5.0
        else:
            raise ValueError("Reputation level must be greater than or equal to 0.1")
        