"""The purpose of this file is to create the CafeStatus class, which will be used to instantiate a Cafe object and house all the Cafe's stats inside the CafeStatus object's attributes."""

import json
from drinks_class import Drink

class CafeStatus:
    """Instantiates a Cafe object and houses all the Cafe's stats inside the CafeStatus object's attributes.
    
    Primary Author: Cristian Enarson
    Claimed Technique: None (class); composition technique 11 claimed in load-inventory method.
    
    """
    def __init__(self, money:float, inventory:list = None, employees:int = 0, reputation:float = 2.5): # Changes baseline default reputation from 0.1 to 2.5 to match STARTING REPUTATION variables.
        """
        Primary Author: Cristian Enarson
        Claimed Technique: None
        """
        
        self.money = money
        self._reputation = reputation
        self.employees = employees
        self.history = []
        if inventory is not None:
            self.inventory = {drink.name: drink for drink in inventory} # Uses 'drink' as an iterator to go 
                                                                        # through the inventory of 'Drink' objects.
        else:
            self.inventory = {}
    
    @property
    def reputation(self):
        """
        Primary Author: Cristian Enarson
        Claimed Technique: None
        """
        return self._reputation
    
    @reputation.setter
    def reputation(self, value):
        """
        Primary Author: Cristian Enarson
        Claimed Technique: None
        """
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Value must be either an integer or a float.")
        elif 5.0 >= value >= 0.0: # changed this to 0.0 instead of 0.1 as a floor so Savannah's code works
            self._reputation = round(float(value), 1)
        elif value > 5.0:
            self._reputation = 5.0
        else:
            self._reputation = 0.0

    def load_inventory(self, filepath: str):
        """Loads drinks from a JSON file and populates the Cafe's inventory (self.inventory)
        
        Primary Author: Cristian Enarson
        Claimed Technique: 4 ('with' statement); 11 (composition of CafeStatus and Drink)
        
        Args:
            filepath (str): Path to the JSON file containing drink data (inventory.json).
        Returns:
            None
        Side effects:
            Populates the CafeStatus object's inventory with Drink objects based on the data in the 
            JSON file.
        """
        with open(filepath, "r") as file_connection:
            menu_data = json.load(file_connection)

        self.inventory = {}
        for name, details in menu_data.items(): # iterates through the dictionary of dictionaries that holds all the 'menu_data' and instantiates all the 
            low_price, high_price = details["price_range"]
            default_price = round((low_price + high_price) / 2, 2)

            drink = Drink(
                name=name,
                price=details.get("price", default_price),
                temperature=details["temperature"],
                item_cost=details["item_cost"],
                price_range=tuple(details["price_range"]),
                appeal=details["appeal"],
                times_sold=details.get("times_sold", 0),
                stock=details.get("stock", 0)
            )
            self.inventory[name] = drink 


# import pandas, will save cafe updates to a file, read file, .hist() results

    def record_history(self, daily_result: dict, filepath: str = "game_history.json"): ### Savannah's code will use this method when the Cafe's daily stats is stored inside 'daily_results'. 
        """Appends a day's results dictionary and saves the history to JSON.
        
        Primary Author: Cristian Enarson
        Claimed Technique: 12 (use of json.dump() and json.load())
        
        Args: 
            daily_result (dict): A dictionary containing the day's results from algorithm.py.
            filepath (str): Path to the JSON file where history will be saved. Defaults to "game_history.json".
            
        Returns:
            None
        
        Side effects:
            Appends the daily_result to the CafeStatus object's history and writes the updated history to the 
            specified JSON file.
        """
        self.history.append(daily_result)
        with open(filepath, "w") as file_connection:
            json.dump(self.history, file_connection, indent=4)
