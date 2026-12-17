"""The purpose of this file is to create the Drink class, which will be used to instantiate all the drinks in the inventory.json file and then populate the CafeStatus object's inventory attribute with Drink objects."""

class Drink:
    """Represents a Drink object with various attributes.    
    Used to instantiate all the drinks in the inventory.json file and then populate the CafeStatus object's 
    inventory attribute with Drink objects.
    
    Primary Author: Cristian Enarson
    Claimed Techniques: None
    """
    def __init__(self, name:str, price:float, temperature, item_cost, price_range, appeal, times_sold:int = 0, stock:int = 0):
        self._name = name   # Important and something that we don't want to be changed.
        self.price = price 
        self.temperature = temperature
        self._stock = stock
        self.times_sold = times_sold
        self.item_cost = item_cost # cost of item to purchase for adding inventory.
        self.price_range = price_range
        self.appeal = appeal
        

    @property
    def name(self):
        """Returns the name of the 'Drink' object.
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        """
        return self._name
    
    @property
    def price(self):
        """Returns the price of the 'Drink' object.
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        """
        return self._price

    @price.setter
    def price(self, value):
        """Sets the price of the Drink object with error handling for type and value.
        
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        """
        
        if isinstance(value, bool) or not isinstance(value, (int, float)): # Error handling with the type. Copied from my previous assignment.
            raise TypeError("Value must be either an integer or a float.")
        elif value > 0:
            self._price = round(float(value), 2)
        else:
            raise ValueError("Price must be greater than $0.00 (you cannot have a drink with a negative price).")

    @property
    def cost(self):
        """Rather than changing Savannah's code where is says 'cost' instead of 'item_cost', this method will make the adjustment instead.
        
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        """
        return self.item_cost

    
    @property
    def stock(self):
        """Returns the stock level of the 'Drink' object.
        
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        """
        return self._stock

    @stock.setter
    def stock(self, value):
        """Sets the stock level of the 'Drink' object with error handling for type and value.
        
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        """
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Value must be an integer.")
        elif value >= 0:
            self._stock = value
        else:
            raise ValueError("Stock amount must be greater than or equal to 0 (you cannot have half of a Drink in stock or a negative amount of a Drink in stock).")        

    def restock(self, amount: int):
        """Adds purchased inventory to the Drink's current 'stock' amount.
        
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        
        Args:
            amount (int): The number of units to add to the Drink's stock.
        Returns:
            None
        Side Effects:
            Modifies the Drink's stock attribute by specified amount.
        """
        if isinstance(amount, bool) or not isinstance(amount, int):
            raise TypeError("Restock amount must be an integer.")
        if amount < 0:
            raise ValueError("Restock amount cannot be negative.")
        self.stock += amount

    def sell(self, demand: int):
        """Processes customer demand against the available stock and returns units sold.
        
        Primary Author: Cristian Enarson
        Claimed Techniques: None
        
        Args:
            demand (int): A number that represents the desire of the customers for a particular drink.
        Returns:
            actual_sold (int): The number of units sold, which is equal to the smaller number between 
            the 'demand' and the available 'stock' of the Drink.
        Side Effects:
            Modifies the Drink's stock attribute by the number of 'actual_sold'.
        """
        
        if isinstance(demand, bool) or not isinstance(demand, int):
            raise TypeError("Demand must be an integer.")
        if demand < 0:
            raise ValueError("Demand cannot be negative.")

        actual_sold = min(demand, self.stock)   # Returns the smaller number between the demand integer and the stock integer for a particular drink.
        self.stock -= actual_sold               # Both this line and the next line modify the attributes for tha particular Drink
        self.times_sold += actual_sold
        return actual_sold
    
    
    