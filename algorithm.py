# stuff needed
# pandas?
# sorting days by profit and would return scores, so key functions most likely.

import pandas as pd
# adding all menu info from the game data
# does it matter to change the name? i'll do it to be safe
_MENU = {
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
    if reputation >= 0 and reputation < 1:
        estimated_customers = base_rate - 20
    elif reputation < 2.0 and reputation >= 1.0:
        estimated_customers = base_rate - 10
    elif reputation >= 2.0 and reputation < 3.0:
        estimated_customers = base_rate
    elif reputation < 4.0 and reputation >= 3.0:
        estimated_customers = base_rate + 10
    elif reputation <= 5.0 and reputation >= 4.0:
        estimated_customers = base_rate + 20
    else:
        raise ValueError
    return estimated_customers

# workflow
# calculate demand based on event 
# calculate reputation based on demand reach
# create a function to simulate the work day, ahve player choose parts and return their score
# create a 2-bar histogram each day to compare the current cafe with opposing cafe
# record the daily results
# function to run all of these on a loop, so 5 rounds?
# determine the winner
# calculate the other cafe's earnings and rep based on player's cafe
# do i need to capitalize each event?? like the word?
# plan on making for event in EVENTS loop at end, so this is run as a loop through each day
def calculate_demand(drink, event, estimated_customers):
    """Calculate how many customers want a specific type of drink."""
    cost, price_range, temperature, appeal = _MENU[drink.name]
    # undo tuples with commas
    demand = estimated_customers * appeal
    # normal day, hot, cold, exam day
    # bcs its in a loop and event is chosen, each val changes. no different things for each day i think
    if temperature == "hot":
        demand = demand * event["hot"]
    else:
        demand = demand * event["cold"]
    # i need to adjist demand based on the selling price
    low_price, high_price = price_range
    if drink.price < round(low_price): # does this let you round the number value
        demand = demand * 1.1
    elif drink.price > round(high_price):
        demand = demand * 0.75
    else:
        demand = demand * 1.0

def calculate_reputation(drinks, demand, sold, reputation):
    change_in_rep = 0
    for drink in drinks:
        cost, price_range, temperature, appeal = _MENU[drink.name]
        low_price, high_price = price_range
        if drink.price < low_price:
            change_in_rep += 0.2
        elif drink.price > high_price:
            change_in_rep -= 0.4
        else:
            change_in_rep += 0.4
    # must keep reputation between 0 and 5
    if reputation < 0:
        raise ValueError
    elif reputation > 5:
        reputation = 5
    
    
    
def game_win(reputation, earnings, other_reputation, other_earnings):
    if reputation > other_reputation and earnings > other_earnings:
        pass
    

def game_over(reputation, earnings, other_reputation, other_earnings):
    if reputation == 0:
        return "The game has been lost, and your reputation is zero. Would you like to try again?"
    # potential input and then re-loop
    elif reputation < other_reputation and earnings < other_earnings:
        pass
    else:
        return game_win(reputation, earnings)
        # or maybe other way arounf??
    
