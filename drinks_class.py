class Drink:
    def __init__(self, name:str, price:float, temperature, times_sold:int, item_cost, price_range, appeal, stock:int = 0):
        self._name = name   # Important and something that we don't want to be changed.
        self.price = price 
        self.temperature = temperature
        self._stock = stock
        self.times_sold = times_sold
        self.item_cost = item_cost # cost of item to purchases
        self.price_range = price_range
        self.appeal = appeal
        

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
        if isinstance(value, bool) or not isinstance(value, (int, float)): # Error handling with the type. Copied from my previous assignment.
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

    def restock(self, amount: int):


    def sell(self, demand: int):

