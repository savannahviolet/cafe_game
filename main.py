from algorithm import create_cafe
import json                 ### This is where the daily report is actually written out for the player to see. - Cristian
import pandas as pd 
from game_data import daily_events


def main():
    print("Welcome to Cafe Game!")

    cafe = create_cafe()

    running = True 
    current_day = 1
    new_day= True
    
    while running and current_day <= 5:

        if new_day: # shows current day and event one when the day starts
            event = daily_events[(current_day - 1) % len(daily_events)]
            print(f"\nDay{current_day}")
            print(event)
            new_day = False


        #Player choices
        print("1. Buy Products")
        print("2. Cafe Satus")
        print("3. End Day")
        print("4. Quit Game")

        player_choice  = input("Choose an option: ")


        if player_choice == "1":
            print ("Buy products selected")

        elif player_choice == "2":
            print("Money:", cafe.money)
            print("Employees:", cafe.employees)
            print("Reputation:", cafe.reputation)
            for item in cafe.inventory:
                drink = cafe.inventory[item]
                print(f"{item} - Stock: {drink.stock}")
        
        


        elif player_choice == "3":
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
        
