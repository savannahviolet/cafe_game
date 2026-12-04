# stuff needed
# pandas?
# sorting days by profit and would return scores, so key functions most likely.

import pandas as pd
# adding all menu info from the game data
# does it matter to change the name? i'll do it to be safe
_MENU_DATA = {
    "Latte": (1.20, (3.50, 5.00), "hot", 0.35),
    "Espresso": (0.80, (2.00, 3.50), "hot", 0.25),
    "Ice Coffee": (1.00, (3.00, 4.50), "cold", 0.25),
    "Smoothie" : (1.80, (4.50, 6.50), "cold", 0.15)
}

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

# did we write down all the events? if so i can just come up with some 
# numbers as day. use dict each piece of info i think needs to be another dictionary
# name, traffic, amount/proportion of each item sold
EVENTS = {1: {"NAME": "Normal Day", "TRAFFIC": 0.6, "HOT": 1.0, "COLD": 1.0}, 
          2: {"NAME": "Cold Day", "TRAFFIC": 1.0, "HOT": 1.5, "COLD": 0.5}, #more hot drinks = good
          3: {"NAME": "Normal Day", "TRAFFIC": 0.6, "HOT": 1.0, "COLD": 1.0}, #more employees for more customers = good
          4: {"NAME": "Hot Day", "TRAFFIC": 1.0, "HOT": 0.5, "COLD": 1.5},  # more hot drinks = good
          5: {"NAME": "Exam Day", "TRAFFIC": 1.5, "HOT": 1.0, "COLD": 1.0}} #more employees for more customers = good

def calculate_customers(reputation, event):
    """Calculates the estimated number of customers based on reputation and daily events."""

    base_rate = BASE_PASSERBY * BUY_RATE
    base_rate = base_rate * event["TRAFFIC"]
    if reputation < 2.0:
        estimated_customers = base_rate - 20
    elif reputation < 3.0 and reputation >= 2.0:
        estimated_customers = base_rate - 10

    elif reputation < 4.0 and reputation >= 3.0:
        estimated_customers = base_rate + 10

    elif reputation <= 5.0 and reputation >= 4.0:
        estimated_customers = base_rate + 20
    else:
        raise ValueError
    return estimated_customers