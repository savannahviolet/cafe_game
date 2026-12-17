"""
The purpose of this file is to run the main game loop for the Daily Grind, handle player menu choices across each day,
and display charts comparing the final results

Primary Author: Ranithma Jayamanne
Claimed Techniques: 3. f-strings containing expressions, 16. visualizing data with pyplot or seaborn
"""

from algorithm import create_cafe, simulate_round, get_rival_results, determine_winner
import json                 ### This is where the daily report is actually written out for the player to see. - Cristian
import pandas as pd 
from game_data import daily_events, DailyModifiers, TOTAL_DAYS
import matplotlib.pyplot as plt

def graph(title, player_result, rival_result):
    """
    Display a bar chart comparing the player's and rival's results
    
    Primary Author: Ranithma Jayamanne
    Claimed Technique: 16. visualizing data with pyplot or seaborn
    """
    labels = ["You", "Rival"]
    values = [player_result, rival_result]

    plt.figure()
    plt.bar(labels, values)
    plt.title(title)
    plt.ylabel("Score")
    plt.show()


def main():
    """
    Run the multi-day cafe simulation loop, daily menus, and final comparison.
    Primary Author: Ranithma Jayamanne
    Claimed Technique: 3. f-strings containing expressions
    """
    print("~旦_ (^O^ ) Welcome to The Daily Grind ~旦_ (^O^ ) !")

    cafe = create_cafe()
    rival_cafe = create_cafe()

    running = True 
    current_day = 1
    new_day= True
    
    while current_day <= TOTAL_DAYS:

        if new_day: # shows current day and event one when the day starts
            event = daily_events[(current_day - 1) % len(daily_events)]
            print(f"\nDay{current_day}")
            print(event)
############################# edits done by savannah
            stock_orders = {}
            prices = {}
            
            for name in cafe.inventory:
                drink = cafe.inventory[name]
                stock_orders[name] = 0
                prices[name] = drink.price
#############################
            new_day = False
# after running the game in the terminal, the player is not actually allowed to buy any stock, and the algo does not calculate anything

        #Player choices
        print("1. Buy Products")
        print("2. Cafe Status")
        print("3. End Day")
        print("4. Quit Game")

        player_choice  = input("Choose an option: ")


        if player_choice == "1":
            print("Buy products selected")
            try:
                employees = int(input("How many employees would you like to hire? (Min 1)\n"))
                if employees < 1:
                    print("You need at least 1 employee. Keeping current staff.")
                else:
                    cafe.employees = employees

                for name in cafe.inventory:
                    drink = cafe.inventory[name]
                    print(f"\n {name}")
                    print(f"Current price: ${drink.price} (Recommended: ${drink.price_range[0]:.2f} - ${drink.price_range[1]:.2f})")
                    print(f"Cost per drink: ${drink.item_cost}")
                    amount = int(input("How many would you like to buy?\n"))
                    
                    if amount < 0:
                        print("You cannot buy a negative amount.")
                    else:
                        stock_orders[name] += amount
                        
                    player_price = float(input("How much would you like to sell the drink for? \n"))
                    if player_price > 0:
                        prices[name] = player_price
                    else:
                        print("The price must be greater than zero.")
                        
                print("Purchases and prices recorded!")
            except ValueError:
                print("Invalid input. Please enter valid numbers.")
                    
        elif player_choice == "2":
            print(f"\n Your cafe's current stats: \n")
            print("Money:", cafe.money)
            print("Employees:", cafe.employees)
            print("Reputation:", cafe.reputation)
            for item in cafe.inventory:
                drink = cafe.inventory[item]
                print(f"{item} - Stock: {drink.stock}")
                print(f"Price: ${drink.price}")
        
        


        elif player_choice == "3":
            # need to add employees            
            mods = DailyModifiers() # this will apply the next days modifiers 
            event.apply_modifiers(mods)
################# This all needed to be in option 1
            # sets all drinks to 0 new stock and keeps their existing prices
            # stock_orders = {}
            # prices = {}
            #for name in cafe.inventory:
               # drink = cafe.inventory[name]
              #  stock_orders[name] = 0
              #  prices[name] = drink.price
            try:
            # this sould now run the day, hopefully :)
            # overspending causes entire game to crash, need to raise error.
                result = simulate_round(cafe, event, stock_orders, prices, cafe.employees, mods)
            except ValueError as err:
                print(f"\n This round cannot be ended.")
                print("Pending stock orders will be reset so you can reorder within your budget.")
                for name in stock_orders:
                    stock_orders[name] = 0
                continue
            
            rival_stock, rival_prices, rival_employees = get_rival_results(rival_cafe, event, mods)
            rival_result = simulate_round(rival_cafe, event, rival_stock, rival_prices, rival_employees, mods, is_player=False)

            print("\nDay ended\n")
            ######### i want the player to see their stats
            print(f"\n Day {current_day} is over.")
            print("\n --- Daily Results ---")
            print("Customers:", result["Customers"])
            print("Revenue: $", round(result["Revenue"], 2))
            print("Expenses: $", round(result["Expenses"], 2))
            print("Profit: $", round(result["Profit"], 2))
            print("Remaining Funds: $", round(cafe.money, 2))
            print("Reputation: ", cafe.reputation)
            print("Employees: ", cafe.employees)
            
            print("\n--- Updated Cafe Stats ---\n")
            
            for item in cafe.inventory:
                drink = cafe.inventory[item]
                print(f"{item} - Stock: {drink.stock}")                
            
            if current_day < TOTAL_DAYS:
                input("\n(✿◠‿◠) Press Enter/Return to continue to the next day (✿◠‿◠)! ")
            current_day += 1
            new_day = True # since day is ended 

        elif player_choice == "4":
            print("ヾ(＾∇＾) Goodbye ヾ(＾∇＾) !")
            running = False 
            break

        else:
            print("Invalid choice. Please chose a number from 1-4") 

    if current_day > TOTAL_DAYS:
        print("\n You have completed all five days!")
        
        print("\n Your Cafe:")
        print("Final Earnings: ", cafe.money)
        print("Final Reputation: ", cafe.reputation)
        
        print("\n Rival Cafe")
        print("Final Earnings: ", rival_cafe.money)
        print("Final Reputation: ", rival_cafe.reputation)
        
        input("\n(*￣Ｏ￣)ノ🥁 To find out who wins, press Enter/Return (*￣Ｏ￣)ノ🥁 ! ")
        winner = determine_winner(cafe, rival_cafe)
        print("\n Final Result")
        print(winner)

        graph("Final Earnings", cafe.money, rival_cafe.money)
        graph("Final Reputation", cafe.reputation, rival_cafe.reputation)

    



if __name__ == "__main__":
    main()
        
