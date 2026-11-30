from abc import ABC, abstractmethod
from cafe import Drink, CafeStatus

# Core settings
# we can change these if we want
STARTING_MONEY = 300.0
TARTGET_MONEY = 1000.0
TOTAL_DAYS = 5 
STARTING_REPUTATAION = 2.5
STARTING_EMPOYEES = 1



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



    
daily_events = [

]
