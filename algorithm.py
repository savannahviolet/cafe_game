# stuff needed
# pandas?
# sorting days by profit and would return scores, so key functions most likely.

import pandas as pd
from drinks_class import Drink
from cafe_status import CafeStatus
from game_data import DailyModifiers, daily_events
# adding all menu info from the game data
# does it matter to change the name? i'll do it to be safe
_MENU = {
    "Latte": (1.20, (3.50, 5.00), "hot", 0.35),
    "Espresso": (0.80, (2.00, 3.50), "hot", 0.25),
    "Ice Coffee": (1.00, (3.00, 4.50), "cold", 0.25),
    "Smoothie" : (1.80, (4.50, 6.50), "cold", 0.15)
}


# did we write down all the events? if so i can just come up with some 
# numbers as day. use dict each piece of info i think needs to be another dictionary
# name, traffic, amount/proportion of each item sold
# EVENTS = {1: {"NAME": "Normal Day", "TRAFFIC": 1.0, "HOT": 1.0, "COLD": 1.0}, 
         # 2: {"NAME": "Cold Day", "TRAFFIC": 1.0, "HOT": 1.5, "COLD": 0.5}, #more hot drinks = good
         # 3: {"NAME": "Normal Day", "TRAFFIC": 1.0, "HOT": 1.0, "COLD": 1.0}, #more employees for more customers = good
        #  4: {"NAME": "Hot Day", "TRAFFIC": 1.0, "HOT": 0.5, "COLD": 1.5},  # more hot drinks = good
         # 5: {"NAME": "Exam Day", "TRAFFIC": 1.5, "HOT": 1.0, "COLD": 1.0}} #more employees for more customers = good

STARTING_MONEY = 300.0
# TARTGET_MONEY = 1000.0 not sure we are using this?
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
        given_price = (low_price + high_price) / 2
        drink = Drink(item, given_price, temperature, cost, price_range, appeal) ### Got rid of the "0, 0" that represented the 'times_sold' and 'quantity' Drink 
                                                                                 ### class parameters ('quantity' was removed, and 'times_sold' was given a default 
                                                                                 ### value of '0' to make it easier for Drink instantiation). - Cristian
        drinks.append(drink)
    return drinks
        
def create_cafe():
    drink_list = build_menu()
    
    cafe = CafeStatus(STARTING_MONEY, drink_list, STARTING_EMPLOYEES, STARTING_REPUTATION)
    return cafe 


# Demand operations
# things I belive are important when judging appeal of products for algorithm.py
# as well as other things like custumers per employee. *WE CAN CHANGE THESE IF WE NEED

BASE_PASSERBY = 150 # base amount of passerbys on a single day
BUY_RATE = 0.6 # 60% of passerbys want a drink at all. increasing reputation can increase BUY_RATE
CUSTOMERS_PER_EMPLOYEE = 60 # how many customers can one employee serve per day
EMPLOYEE_COST = 60 # how much to get aditional employees (or we can make it cost per day)

# build events into algorithm file
def pick_event(day):
    """ the event for a givin day"""
    return daily_events[(day - 1) % len(daily_events)] 

def get_modifiers(event):
    """ Add DailyEvent to daily modifiers"""
    mods = DailyModifiers()
    event.apply_modifiers(mods)
    return mods

def calculate_customers(reputation, event):
    """Calculates the estimated number of customers based on reputation and daily events."""

    base_rate = BASE_PASSERBY * BUY_RATE
    # i think i need to delete the dict. is it x.x.x?? to get the part of another thing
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
    """Calculate how many customers want a specific type of drink."""    # undo tuples with commas
    demand = estimated_customers * drink.appeal
    # normal day, hot, cold, exam day
    # bcs its in a loop and event is chosen, each val changes. no different things for each day i think
    if drink.temperature == "hot":
        demand = demand * event["HOT"]
    else:
        demand = demand * event["COLD"]
    # i need to adjist demand based on the selling price
    low_price, high_price = drink.price_range
    if drink.price < round(low_price): # does this let you round the number value
        demand = demand * 1.1
    elif drink.price > round(high_price):
        demand = demand * 0.75
        demand = demand * 1.0
    return int(demand)  ### Force demand to be an integer so that the float math whne setting the stock later in your code doesn't cause an error 
                        ### due to the Drink.stock setter constraint of stock needing to be an integer. - Cristian



def calculate_reputation(cafe, demands, sales):
    change_in_rep = 0
    for item in cafe.inventory:
        drink = cafe.inventory[item]
        # i realize i do this multiple times, so idk if i need to do this again cost, price_range, temperature, appeal = _MENU[item.name]
        low_price, high_price = drink.price_range
        if drink.price < low_price:
            change_in_rep += 0.2
        elif drink.price > high_price:
            change_in_rep -= 0.4
        else:
            change_in_rep += 0.4
        # i need to calculate the demand met to see if that changes the rep as well
        total_demand = 0
        total_sold = 0
        
        for item in demands:
            # i forgot to give demands the values
            total_demand += demands[item]
            total_sold += sales[item]
            
        if total_demand > 0:
            if total_sold - total_demand >= 0:
                change_in_rep += 0.3
            elif total_sold - total_demand < 0:
                change_in_rep -= 0.3
    # must keep reputation between 0 and 5
    if reputation <= 0:
        # might make a game_over for this earlier on
        reputation = 0.1
    elif reputation > 5:
        reputation = 5      
    new_reputation = cafe.reputation + change_in_rep
    cafe.reputation = new_reputation
    return new_reputation
    

# now use all of this to simulate a day
def simulate_round(cafe, other_reputation, event, stock_orders, prices, employees):
    # should chosen costs be out the whole time?
    # the chosen cost va;ue shpuld probs be out
    chosen_costs = 0

    for name in cafe.inventory:
        drink = cafe.inventory[name]
    # how do i calculate drink price??
        drink.price = prices[name]
        # i need to find all the other equal things  
        drink_amount = stock_orders[name]
            # i forgot to get limits... oops
        if drink_amount < 0:
            raise ValueError("You cannot have negative stock.")
            # calculate the amount a user is purchasing
        chosen_costs = chosen_costs + (drink.cost * drink_amount)
        # need to provide errors for every possibility to have a zero value
    ############################################################################# Everything in this section (between the comment lines) I unindented so that 
                                                                                # it isn't nested in the 'for name in cafe.inventory' loop - Written by Cristian
    if employees < 1:
        raise ValueError("You need at least one employee.")
    employee_cost2 = employees * EMPLOYEE_COST
    # putting a 2 just to ensure that py doesnt treat both as the same value
    
    # should i put toal expenses here? 
    # check parameters for whole project
    total_expenses = chosen_costs + employee_cost2
    
    if total_expenses > cafe.money:
        raise ValueError("Your cafe does not have enough money. \n")
    # i realize i need to make messages...oops
    # add the puchased stock to inventory, amount is current stock plus purchased
    for item in cafe.inventory:
        drink = cafe.inventory[item]
        drink.stock = drink.stock + stock_orders[item]
        
    # how do i make sure the number of employees updates?
    cafe.employees = employees
        
    # use calculate customers function 
    customers = calculate_customers(cafe.reputation, event)
    drink_demand = {}
    for item in cafe.inventory:
        drink = cafe.inventory[item]
        
        demand = calculate_demand(drink, event, customers)
        # use the same value 
        drink_demand[item] = demand ### This needs to be flipped around because you're creating an entirely new dictionary and trying to read a non-existent 
                                    ### key 'item' in that new dictionary that you're storing in "demand". When flipped, the demand is added to the value 
                                    ### side in the drink_demand dictionary where the key is 'item'.
#################################################################################
######################################################## Written by Cristian. Explaination: Because I created a Drink class method named sell(), we can just call in 
                                                    #### here (imported from the drink_class.py file)
    sales = {}
    earnings = 0
    for item in cafe.inventory:
        drink = cafe.inventory[item]  # Fixed typo (was 'name')
        demand = drink_demand[item]

        # Drink.sell() caps at stock, updates stock & times_sold safely
        amount_sold = drink.sell(demand)
        sales[item] = amount_sold
        earnings += (amount_sold * drink.price)
########################################################
    profit = earnings - total_expenses
    cafe.money = cafe.money + profit
    calculate_reputation(cafe, drink_demand, sales)
    
    # we will put goal earnings here for now
   # cost, price_range, temperature, appeal = _MENU[name]
    # low_price, high_price = price_range
    
    
  #  goal_earnings = (low_price + high_price ) / 2
    
   # if event["NAME"] == "School Fair" or event["NAME"] == "Exam Day":        
       # goal_earnings = goal_earnings * 80
  #  else:
       # goal_earnings = goal_earnings * 60
    
    daily_result = {"Customers": customers, # Fix formatting here to make it look cleaner - Cristian
                    "Demand": drink_demand, 
                    "Sales": sales,
                    "Revenue": earnings, 
                    "Expenses": total_expenses, 
                    "Profit": profit,
                    "Money": cafe.money, 
                    "Reputation": cafe.reputation}
        
    return daily_result ### This variable is important with relation to the 'cafe_status.py' file's 'record_history' method when we want to start to visualize the daily stats.

# need to get the decisions from the rival cafe
def get_rival_results(event):
    rival_prices = {}
    
    for item in _MENU:
        cost, price_range, temperature, appeal = _MENU[item]
        low_price, high_price = price_range
        
        rival_prices[item] = (low_price + high_price) / 2
        # not sure if i should do more to make it more likely that the other cafe loses
        
        # i think we should make both have 60
        if event["NAME"] == "Cold Day":
            rival_stock = {"Latte": 30, "Espresso": 25, "Ice Coffee": 5, "Smoothie": 10}
        elif event["NAME"] == "Hot Day": 
            rival_stock = {"Latte": 5, "Espresso": 10, "Ice Coffee": 30, "Smoothie": 25}
            
        # how should i do exam day?
        # i think based on the calculations for normal event, total is 80
        elif event["NAME"] == "School Fair" or event["NAME"] == "Exam Day":
            rival_stock = {"Latte": 25, "Espresso": 20, "Ice Coffee": 25, "Smoothie": 10}
        else:
            rival_stock = {"Latte": 20, "Espresso": 15, "Ice Coffee": 15, "Smoothie": 10}
            
        # traffic 
        if event["TRAFFIC"] >= 1.5:
            rival_employees = 2
        else:
            rival_employees = 1
            
        return rival_stock, rival_prices, rival_employees
# employees

# rep (?)
        # if rep is 4.0 at our cafe, -0.4 at rival? if rep is 5.0, -1.0
        # if our cafe's earnings are past a goal/threshold, loss in earnings for opposing cafe
        # goal earnings for each day have to be calculated based on mean price of the drinks.
        # ill figure that out 
        # placed on line 224 !!!!!!!!!!!!
        # goal_earnings = (low_price + high_price ) / 2
        
       #  if event["NAME"] == "School Fair" or event["NAME"] == "Exam Day":        
            # goal_earnings = goal_earnings * 80
        # else:
            # goal_earnings = goal_earnings * 60
        
        
        
def compare_day(player_results, rival_results):
    if (player_results["Profit"] > rival_results["Profit"] and 
        player_results["Reputation"] > rival_results["Reputation"]): ### Fixed some capitalization discrepancies between this compare_day function and the 
                                                                     ### following record_day function (would've otherwise raised a 'KeyError'). - Cristian
        return "Player is winning"
    elif (rival_results["Profit"] > player_results["Profit"] and 
        rival_results["Reputation"] > player_results["Reputation"]):
        return "Rival is winning"
    else:
        return "Tie; neither is winning"
# realized punctuation and caps have errors. check in next run through ### Resolved (good catch) - Cristian 

def record_day(day, event, player_results, rival_results): ### Adjusted formating so that it is easier to read. - Cristian
    daily_result = compare_day(player_results, rival_results)
    results = {"Day": day, 
               "Event": event["NAME"], 
               "Player's profit": player_results["Profit"], 
               "Rival's profit": rival_results["Profit"], 
               "Player's reputation": player_results["Reputation"],
               "Rival's reputation": rival_results["Reputation"], 
               "Player's money": player_results["Money"],
               "Rival's money": rival_results["Money"], 
               "Player's customers": player_results["Customers"],
               "Rival's customers": rival_results["Customers"], 
               "Results": daily_result}
    return results 
    # why is it saying that its not defined
    # day event profit rep money customers result


def game_win(reputation, earnings, other_reputation, other_earnings):
    if reputation > other_reputation and earnings > other_earnings:
        pass
    

def game_over(reputation, earnings, other_reputation, other_earnings, cafe):
    if reputation == 0 or cafe.money <= 0:
        return "The game has been lost, and your reputation is zero. Would you like to try again?"
    # potential input and then re-loop
   # elif reputation < other_reputation and earnings < other_earnings:
        # pass
    # else:
        # return game_win(reputation, earnings)
        # or maybe other way arounf??
# i think i need the different cafes defined in main. ill have nenuki do that !!!!!!!
# profit counts one day, money counts total
def determine_winner(player_cafe, rival_cafe):
    if (player_cafe.money > rival_cafe.money and 
            player_cafe.reputation > rival_cafe.reputation):
        return "The player's cafe has won!"
    elif (rival_cafe.money > player_cafe.money and 
            rival_cafe.reputation > player_cafe.reputation):
        return "The rival's cafe has won!"
    else:
        return "Tie; neither cafe wins"

# def result_table(history):
# look up how to make histogram
# df.hist?
   # table = df.hist 
# i think i need to write the results to the JSON, and then read the JSON again? or should another person do that?
# could be under cafe status?

# send to csv ?
def write_results (results):
    with open("hist_results.csv", "w") as r_file:
        r_file.write("Day, Event, Player's profit, Rival's profit, Player's reputation, Rival's reputation, Player's money, Rival's Money, Player's customers, Rival's customers, Results")
# slides say nothing about how to write to a csv
# i think i would then write each final result to the csv?
# would it be results[header/item]
# do i do one big or all separated?
# all separated to be safe for nowzzz
        r_file.write(results["Day"], results["Event"], results["Player's profit"], results["Rival's profit"], results["Player's reputation"], results["Rival's reputation"], results["Player's money"], results["Rival's Money"], results["Player's customers"], results["Rival's customers"], results["Results"])
    # do i need this  df = pd.DataFrame([results])
# if im doing each dsy, do i need to write by day????
# so confused
# i think i have to do the first part at the beginning and write by day
# i know i need headers, so i think i write by each header
