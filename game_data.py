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
class DailyEvent(ABC):
    def __init__(self, name, description:str) -> None: 
        self.name = name
        self.description = description

    @abstractmethod
    def apply_modifiers(self):
        pass

    def __str__(self):
        return f"---- Daily Event ----\n{self.description}"




daily_events = [

]
