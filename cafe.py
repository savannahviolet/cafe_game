# This Cafe module would need to have 'Drink' objects and we could have a 'CafeStatus' object (likley modified in the algorithm.py 
# file) and it would HAVE 'Drink' objects.

class Drink:
    def __init__(self, name:str, price:float, temperature, times_sold:int):
        self.name = name
        self.price = price 
        self.temperature = temperature
        self.times_sold = times_sold


class CafeStatus:
    def __init__(self, money:float, reputation:int, employees:int, inventory):
        self.money = money
        self.reputation = reputation
        self.employees = employees
        self.inventory = []
        

