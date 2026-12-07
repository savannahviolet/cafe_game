# stuff needed
# pandas?
# sorting days by profit and would return scores, so key functions most likely.

import pandas as pd
from drinks_class import Drink
from cafe_status import CafeStatus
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
STARTING_REPUTATION = 2.5
STARTING_EMPLOYEES = 1

# i'm not sure if i need to do this or someone else does, but user's cafe needs to be created
# and maybe build menu?
# we need the starting recommended amount for the user
# how do we have the user choose the proce?
def build_menu():
    drinks = []
    for item in _MENU:
        cost, price_range, temperature, appeal = _MENU[item]
        low_price, high_price = price_range 
        original_price = (low_price + high_price) / 2
        drink_indv = Drink(item, original_price, temperature, 0, 0, 0)
        drinks.append(drink_indv)
        
def create_cafe():
    drink_list = build_menu()
    
    cafe = CafeStatus(STARTING_MONEY, drink_list, STARTING_EMPLOYEES, STARTING_REPUTATION)


# Demand operations
# things I belive are important when judging appeal of products for algorithm.py
# as well as other things like custumers per employee. *WE CAN CHANGE THESE IF WE NEED

BASE_PASSERBY = 150 # base amount of passerbys on a single day
BUY_RATE = 0.6 # 60% of passerbys want a drink at all. increasing reputation can increase BUY_RATE
CUSTOMERS_PER_EMPLOYEE = 60 # how many customers can one employee serve per day
EMPLOYEE_COST = 60 # how much to get aditional employees (or we can make it cost per day)

<<<<<<< HEAD
=======
# i'm not sure if i need to do this or someone else does, but user's cafe needs to be created
# and maybe build menu?
# we need the starting recommended amount for the user
# how do we have the user choose the proce?
def build_menu():
    drinks = []
    for item in _MENU:
        cost, price_range, temperature, appeal = _MENU[item]
        low_price, high_price = price_range 
        original_price = (low_price + high_price) / 2
        drink_indv = Drink(item, original_price, temperature, 0, 0, 0)
        drinks.append(drink_indv)
        
def create_cafe():
    drink_list = build_menu()
    
    cafe = CafeStatus(STARTING_MONEY, drink_list, STARTING_EMPLOYEES, STARTING_REPUTATION)



DAY_1 = DailyModifiers(1.0, 1.0, 1.0, 1.0, 0.0) #im not sure whether i'm gonna use 1 and have the avg amount of hot vs cold drinks or just 0.5 as base for half of all total sold
DAY_2 = DailyModifiers(1.0, 1.5, 0.5, 1.0, 0.0)
DAY_3 = DailyModifiers(1.5, 1.0, 1.0, 1.0, 0.0)
DAY_4 = DailyModifiers(1.0, 0.25, 1.75, 1.0, 0.0)
DAY_5 = DailyModifiers(0.5, 1.0, 1.0, 1.0, 0.0)

>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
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
<<<<<<< HEAD
    # i think i need to delete the dict. is it x.x.x?? to get the part of another thing
    base_rate = base_rate * event["TRAFFIC"]
=======
    event_rate = base_rate * event["TRAFFIC"]
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
    if reputation >= 0 and reputation < 1:
        estimated_customers = base_rate - 20
    elif reputation < 2.0 and reputation >= 1.0:
        estimated_customers = base_rate - 10
<<<<<<< HEAD
    elif reputation >= 2.0 and reputation < 3.0:
        estimated_customers = base_rate
    elif reputation < 4.0 and reputation >= 3.0:
=======
    elif reputation >= 2.0 and reputation <= 3.0:
        estimated_customers = base_rate
    elif reputation <= 4.0 and reputation > 3.0:
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
        estimated_customers = base_rate + 10
    elif reputation <= 5.0 and reputation >= 4.0:
        estimated_customers = base_rate + 20
    else:
        raise ValueError
    return estimated_customers
<<<<<<< HEAD

=======
   
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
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
<<<<<<< HEAD
        demand = demand * event["HOT"]
=======
        demand = demand * event["HOT"]   
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
    else:
        demand = demand * event["COLD"]
    # i need to adjist demand based on the selling price
    low_price, high_price = price_range
    if drink.price < round(low_price): # does this let you round the number value
        demand = demand * 1.1
    elif drink.price > round(high_price):
        demand = demand * 0.75
    else:
        demand = demand * 1.0
<<<<<<< HEAD
    return demand


=======
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)

def calculate_reputation(drinks, cafe, reputation):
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
<<<<<<< HEAD
        reputation = 5      
    new_reputation = cafe.reputation + change_in_rep
    

=======
        reputation = 5
    
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
# now use all of this to simulate a day
def simulate_round(cafe, other_reputation, event, stock_orders, prices, employees):
    for name in cafe.inventory:
        drink = cafe.inventory[name]
    # how do i calculate drink price??
        drink.price = prices[name]
        chosen_costs = 0
        for name in cafe.inventory:
            cost, price_range, temperature, appeal = _MENU[name]
            drink_amount = stock_orders[name]
            # calculate the amount a user is purchasing
        chosen_costs = chosen_costs + (cost * drink_amount)
        employee_cost = employees * EMPLOYEE_COST
        # add the puchased stock to inventory, amount is current stock plus purchased
        for item in cafe.inventory:
            drink = cafe.inventory[item]
            drink.stock = drink.stock + stock_orders[item]
            
        # use calculate customers function 
        customers = calculate_customers(cafe.reputation, other_reputation, event)
        drink_demand = {}
        for item in cafe.inventory:
            drink = cafe.inventory[item]
            
            drink_demand = calculate_demand(drink, event, estimated_customers=customers)
<<<<<<< HEAD
        
    

=======
    
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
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
<<<<<<< HEAD
        # or maybe other way arounf??

    
=======
        # or maybe other way arounf??
>>>>>>> ab1956e (Git deleted everything from my branch so I added everything again.)
