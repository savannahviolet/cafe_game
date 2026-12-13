
from abc import ABC, abstractmethod
from drinks_class import Drink
from cafe_status import CafeStatus

# Core settings
# we can change these if we want
STARTING_MONEY = 300.0
TARTGET_MONEY = 1000.0
TOTAL_DAYS = 5 
STARTING_REPUTATAION = 2.5
STARTING_EMPOYEES = 1

# Demand operations
# things I belive are important when judging appeal of products for algorithm.py
# as well as other things like custumers per employee. *WE CAN CHANGE THESE IF WE NEED

BASE_PASSERBY = 150 # base amount of passerbys on a single day
BUY_RATE = 0.6 # 60% of passerbys want a drink at all. increasing reputation can increase BUY_RATE
CUSTOMERS_PER_EMPLOYEE = 60 # how many customers can one employee serve per day
EMPLOYEE_COST = 60 # how much to get aditional employees (or we can make it cost per day)

# Build Menu
# name: (cost, ideal price range, temp, *appeal share)
_MENU = {
    "Latte": (1.20, (3.50, 5.00), "hot", 0.35),
    "Espresso": (0.80, (2.00, 3.50), "hot", 0.25),
    "Ice Coffee": (1.00, (3.00, 4.50), "cold", 0.25),
    "Smoothie" : (1.80, (4.50, 6.50), "cold", 0.15)
}

def build_menu():

    drinks = []
    for name, (item_cost, price_range, temperature, appeal) in _MENU.items():
        price = round(sum(price_range) / 2, 2) # assuming we are doing a cost of drink to buy and price that you sell to customers
        drinks.append(Drink(name, price, temperature, item_cost, price_range, appeal)) #  type: ignore this gives error because some of these things are not in the Drink Class 
        
    return drinks

# appeal is fraction of interested customers that want a particular drink. appeal shares must have a sum of 1.0 
# im thinking that we have some formula that defines appeal

# daily events
class DailyModifiers:

    def __init__(self, traffic=1.0, hot=1.0, cold=1.0, stock=1.0, reputation=0.0) -> None:
        self.traffic = traffic
        self.hot = hot
        self.cold = cold
        self.stock = stock
        self.reputation = reputation

    def __repr__(self) -> str:
        return (f"DailyModifiers(trafic={self.traffic}, hot={self.hot}, cold={self.cold}, stock={self.stock}, reputation={self.reputation})")
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, DailyModifiers):
            return NotImplemented
        return (self.traffic == other.traffic and self.hot == other.hot and
                self.cold == other.cold and self.stock == other.stock and
                self.reputation == other.reputation 
                )


class DailyEvent(ABC):
    def __init__(self, name, description:str) -> None: 
        self.name = name
        self.description = description

    @abstractmethod
    def apply_modifiers(self, mods: DailyModifiers):
        """ Change the days modifiers"""

    def __str__(self):
        return f"---- Daily Event : {self.name} ----\n{self.description}"

# creating the daily events

class InventoryEvent(DailyEvent): # event that effects stock
    def __init__(self, name, description: str, stock) -> None:
        super().__init__(name, description)
        self.stock = stock

    def apply_modifiers(self, mods: DailyModifiers):
        mods.stock *= self.stock

class TrafficEvent(DailyEvent): # event that effects traffic and weather
    def __init__(self, name, description: str, hot, cold, traffic) -> None:
        super().__init__(name, description)
        self.hot = hot
        self.cold = cold
        self.traffic = traffic

    def apply_modifiers(self, mods: DailyModifiers):
        mods.hot *= self.hot
        mods.cold *= self.cold
        mods.traffic *= self.traffic


class WeatherEvent(DailyEvent): # event that effects weather
    def __init__(self, name, description: str, cold, hot, traffic) -> None:
        super().__init__(name, description)
        self.cold = cold
        self.hot = hot
        self.traffic = traffic

    def apply_modifiers(self, mods: DailyModifiers):
        mods.cold *= self.cold
        mods.hot *= self.hot
        mods.traffic *= self.traffic

class ReputationEvent(DailyEvent): # event that effects reputation
    def __init__(self, name, description: str, reputation) -> None:
        super().__init__(name, description)
        self.reputation = reputation

    def apply_modifiers(self, mods: DailyModifiers):
        mods.reputation += self.reputation

class NormaldayEvent(DailyEvent): # nothing happens
    def apply_modifiers(self, mods: DailyModifiers):
        pass

    
daily_events = [
    NormaldayEvent("Normal Day", "wow today is so normal isn't it?"),
    InventoryEvent("Supply Shortage", "Oh no!! Your suppliers latest shipment got robed, only a part of your stock arived", stock=0.7),
    TrafficEvent("Block Party!", "The block party brings huge crowds past your cafe!", hot=1.0, cold=1.0, traffic=1.5),
    WeatherEvent("Rainstorm", "Heavy rain keeps people indoors, but people seem to be seeking some warm drinks", cold=0.8, hot=1.2, traffic=0.7),
    ReputationEvent("Owner Canceled?", "A post on social media is canceling the owner of the rival cafe. I guess this is good for you...", reputation=0.3)
]
