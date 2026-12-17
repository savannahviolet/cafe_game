# stuff needed
# pandas?
# sorting days by profit and would return scores, so key functions most likely.
# import json
# import pandas as pd                   ### Both the import pandas and import json was unused, their need is in other files, not algorithm.py. - Cristian
from drinks_class import Drink
from cafe_status import CafeStatus


from game_data import (DailyModifiers, daily_events, STARTING_MONEY, TOTAL_DAYS, STARTING_REPUTATION, STARTING_EMPLOYEES, BASE_PASSERBY, BUY_RATE, CUSTOMERS_PER_EMPLOYEE, EMPLOYEE_COST)

        
def create_cafe(filepath: str = "inventory.json"):    
    cafe = CafeStatus(STARTING_MONEY, employees= STARTING_EMPLOYEES, reputation= STARTING_REPUTATION)
    cafe.load_inventory(filepath)
    return cafe 



# build events into algorithm file
def pick_event(day):
    """Selects the event for the given day."""
    return daily_events[(day - 1) % len(daily_events)] 

def get_modifiers(event):
    """ Add DailyEvent to daily modifiers."""
    mods = DailyModifiers()
    event.apply_modifiers(mods)
    return mods

def calculate_customers(reputation, mods):
    """Calculates the estimated number of customers based on reputation and daily events."""

    base_rate = BASE_PASSERBY * BUY_RATE * mods.traffic
    # Ok i made cacluate customers be effected by the daily events and fixed it up a bit -Daniel

    if reputation < 1.0:
        adjustement = -20
    elif reputation < 2.0:
        adjustement = -10
    elif reputation < 3.0:
        adjustement = 0
    elif reputation < 4.0:
        adjustement = 10
    else:
        adjustement = 20
    return int(base_rate + adjustement) # i changed the way the if staments works and the tests should not pass
# workflow
# calculate demand based on event 
# calculate reputation based on demand reach
# create a function to simulate the work day, have player choose parts and return their score
# create a 2-bar histogram each day to compare the current cafe with opposing cafe
# record the daily results
# function to run all of these on a loop, so 5 rounds?
# determine the winner
# calculate the other cafe's earnings and rep based on player's cafe
# do i need to capitalize each event?? like the word?
# plan on making for event in EVENTS loop at end, so this is run as a loop through each day
def calculate_demand(drink, mods, estimated_customers):
    """Calculate how many customers want a specific type of drink."""    # undo tuples with commas
    demand = estimated_customers * drink.appeal
    # normal day, hot, cold, exam day
    # bcs its in a loop and event is chosen, each val changes. no different things for each day i think
    if drink.temperature == "hot":
        demand = demand * mods.hot
    else:
        demand = demand * mods.cold
    # i need to adjist demand based on the selling price
    low_price, high_price = drink.price_range
    if drink.price < low_price: # does this let you round the number value ### There is no need to round these values because it gets rid 
                                                                           ### of the high_price maxmimum  and low_price minimum. - Cristian
        demand = demand * 1.1
    elif drink.price > high_price:
        demand = demand * 0.75
    return int(demand)  ### Force demand to be an integer so that the float math whne setting the stock later in your code doesn't cause an error 
                        ### due to the Drink.stock setter constraint of stock needing to be an integer. Also got rid of 'demand = demand * 1' since 
                        ### that doesn't actually do anything - Cristian



def calculate_reputation(cafe, demands, sales):
    """Calculates the player's reputation based on their item pricing."""
    change_in_rep = 0
    total_demand = 0 # moved total_demand and total_sold outside of the for loop which was causing an issue - Daniel
    total_sold = 0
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
   # found out it was already instantiated 
    cafe.reputation = cafe.reputation + change_in_rep
    return cafe.reputation
    

# now use all of this to simulate a day
def simulate_round(cafe, event, stock_orders, prices, employees, mods, is_player: bool = True): ### Added is_player argument so that we can use 
    """Runs the overall game based on player's decisions."""
                                                                                                ### this function for both the player's cafe and 
                                                                                                ### the rival's cafe (without it, the ReputationEvent 
                                                                                                ### will just increase both Cafe's reputations). - Cristian
                                                                    ### NOTE: In 'main.py', when simulating the Rival Cafe's day, make 
                                                                    ### sure to set the is_player boolean parameter to 'False'!!!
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
        chosen_costs = chosen_costs + (drink.item_cost * drink_amount) # Fixed an error: the atribute in cafe.inventory is called item_cost insted of cost - Daniel
        # need to provide errors for every possibility to have a zero value
    ############################################################################# Everything in this section (between the comment lines) I unindented so that 
                                                                                # it isn't nested in the 'for name in cafe.inventory' loop - Written by Cristian
    if employees < 1:
        raise ValueError("You need at least one employee.")
    employee_cost2 = employees * EMPLOYEE_COST
    total_expenses = chosen_costs + employee_cost2
    
    if total_expenses > cafe.money:
        raise ValueError("Your cafe does not have enough money. \n")
    # add the puchased stock to inventory, amount is current stock plus purchased

#######################################################################
    # for item in cafe.inventory:
    #     drink = cafe.inventory[item]
    #     drink.stock = drink.stock + stock_orders[item]
    # # now need to have stock modifiers 
    #     drink.stock = int(drink.stock * mods.stock)               ### This doesn't use the restock method and actually gets rid of all the 
                                                                    ### stock that is left over from the previous day; I commented it out 
                                                                    ### and replaced it with a loop that uses the restock method that adds 
                                                                    ### to the current stock rather than replace it. - Cristian 
    
    for item, drink in cafe.inventory.items():
        delivered_stock = int(stock_orders[item] * mods.stock)
        drink.restock(delivered_stock)
#######################################################################
        

    cafe.employees = employees
        
    # use calculate customers function 
    customers = calculate_customers(cafe.reputation, mods)
    # forgot to createa customer limit...
    # 60 customers per employee
    customers = min(customers, employees * CUSTOMERS_PER_EMPLOYEE)
    drink_demand = {}
    for item in cafe.inventory:
        drink = cafe.inventory[item]
        
        demand = calculate_demand(drink, mods, customers)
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
    if is_player:                                       ### I added this line so that the cafe's reputation is updated based on the 'ReputationEvent' modifier 
        cafe.reputation += mods.reputation              ### that is imported from 'game_data.py'. - Cristian
    else:
        cafe.reputation -= mods.reputation 
    
    daily_result = {"Customers": customers,             ### Fix formatting here to make it look cleaner - Cristian
                    "Demand": drink_demand, 
                    "Sales": sales,
                    "Revenue": earnings, 
                    "Expenses": total_expenses, 
                    "Profit": profit,
                    "Money": cafe.money, 
                    "Reputation": cafe.reputation}
        
    return daily_result                                 ### This variable is important with relation to the 'cafe_status.py' file's 
                                                        ### 'record_history' method when we want to start to visualize the daily stats.

def get_rival_results(rival_cafe, event, mods):
    """Generates the amount of items the rival purchases depending on the day."""
    rival_prices = {}
    
    for item, drink in rival_cafe.inventory.items():
        low_price, high_price = drink.price_range
        
        rival_prices[item] = (low_price + high_price) / 2        
    if event.name == "Rainstorm":
        rival_stock = {"Latte": 30, "Espresso": 25, "Ice Coffee": 5, "Smoothie": 10}
    elif event.name == "Block Party!": 
        rival_stock = {"Latte": 25, "Espresso": 20, "Ice Coffee": 25, "Smoothie": 10}
        
    else:
        rival_stock = {"Latte": 20, "Espresso": 15, "Ice Coffee": 15, "Smoothie": 10}
        
    # traffic 
    if event.name == "Block Party!":
        rival_employees = 2
    else:
        rival_employees = 1
        # thinking of how rep should be changes
        # potential error in rival not having enough money when buying stock
    stock_cost = 0
    for item in rival_stock:
        drink = rival_cafe.inventory[item]
        stock_cost += drink.item_cost * rival_stock[item]
        
        # emsure rival can afford
    if stock_cost + (rival_employees * EMPLOYEE_COST) > rival_cafe.money:
        rival_employees = 1
        # also need to make sure to limit drinks / stock purchases
    while stock_cost + (rival_employees * EMPLOYEE_COST) > rival_cafe.money and stock_cost > 0:
        for item in rival_stock:
            if rival_stock[item] > 0:
                rival_stock[item] -= 1
        stock_cost = 0
        # start over for stock amounts
        for item in rival_stock:
            drink = rival_cafe.inventory[item]
            stock_cost += drink.item_cost * rival_stock[item]
    
    return rival_stock, rival_prices, rival_employees
        
        
        
def compare_day(player_results, rival_results):
    """Shows the current difference """
    if (player_results["Profit"] > rival_results["Profit"] and 
        player_results["Reputation"] > rival_results["Reputation"]): ### Fixed some capitalization discrepancies between this compare_day function and the 
                                                                     ### following record_day function (would've otherwise raised a 'KeyError'). - Cristian
        return "Player is winning"
    elif (rival_results["Profit"] > player_results["Profit"] and 
        rival_results["Reputation"] > player_results["Reputation"]):
        return "Rival is winning"
    else:
        return "Tie; neither is winning"

def record_day(day, event, player_results, rival_results): ### Adjusted formating so that it is easier to read. - Cristian
    """Records the player's results depending on their decisions during the game day."""
    daily_result = compare_day(player_results, rival_results)
    results = {"Day": day, 
               "Event": event.name, 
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


def determine_winner(player_cafe, rival_cafe):
    """Determines the winner of the game based on earnings and reputation."""
    if (player_cafe.money > rival_cafe.money and 
            player_cafe.reputation > rival_cafe.reputation):
        return "☆(≧▽≦)☆ The player's cafe has won ☆(≧▽≦)☆ !"
    elif (rival_cafe.money > player_cafe.money and 
            rival_cafe.reputation > player_cafe.reputation):
        return "（◞‸◟） The rival's cafe has won （◞‸◟) !"
    else:
        return "(ㆆ ᴗ ㆆ) Tie; neither cafe wins (ㆆ ᴗ ㆆ)"


# def write_results (results):                  ### There is no need for this to exists because we can just use the imported module 
                                                ### to do CafeStatus.record_history() to save the history write it to the record 
                                                ### file. - Cristian 
#     with open("cafe_results.json", "w") as r_file:
#         json.dump(results, r_file)
# need this all to be looped