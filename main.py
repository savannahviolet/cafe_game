from algorithm import create_cafe, simulate_round
import json                 ### This is where the daily report is actually written out for the player to see. - Cristian
import pandas as pd 
from game_data import daily_events, DailyModifiers, TOTAL_DAYS


def main():
    print("Welcome to Cafe Game!")

    cafe = create_cafe()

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
        print("2. Cafe Satus")
        print("3. End Day")
        print("4. Quit Game")

        player_choice  = input("Choose an option: ")


        if player_choice == "1":
            print ("Buy products selected")
            ############################# edits done by savannah
            # giving the plauyer the drink options and selection
            # also need to do price
            for name in cafe.inventory:
                drink = cafe.inventory[name]
                
                print(f"\n {name}")
                print(f"Current price: ${drink.price}")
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
                    
            print("Purchases recorded!")
                    
        elif player_choice == "2":
            print("Money:", cafe.money)
            print("Employees:", cafe.employees)
            print("Reputation:", cafe.reputation)
            for item in cafe.inventory:
                drink = cafe.inventory[item]
                print(f"{item} - Stock: {drink.stock}")
        
        


        elif player_choice == "3":
            mods = DailyModifiers() # this will apply the next days modifiers 
            event.apply_modifiers(mods)

            # sets all drinks to 0 new stock and keeps their existing prices
            stock_orders = {}
            prices = {}
            for name in cafe.inventory:
                drink = cafe.inventory[name]
                stock_orders[name] = 0
                prices[name] = drink.price

            # this sould now run the day, hopefully :)
            result = simulate_round(cafe, event, stock_orders, prices, cafe.employees, mods)

            print("Day ended")
            current_day += 1
            new_day = True # since day is ended 

        elif player_choice == "4":
            print("Goodbye!")
            running = False 

        else:
            print("Invalid choice. Please chose a number from 1-4") 


if __name__ == "__main__":
    main()
        
