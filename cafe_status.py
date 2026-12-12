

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
    
    # histogram goes here?
# import pandas, will save cafe updates to a file, read file, .hist() results
