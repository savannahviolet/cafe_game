# Purpose Of Each File: ################################################################################################
- `drinks_class.py` -- Stores the 'Drink' class and represents each menu item's name, selling price (with validation), purchase cost ('item_cost' / 'cost'), 'temperature', fair 'price_range', customer 'appeal', 'stock' count (with validation), and sales counter, along with 'restock()' and 'sell()' methods (with validation).
- `cafe_status.py` -- Stores the 'CafeStatus' class and tracks the Cafe's 'money', 'employees', 'reputation', 'history' list, and 'inventory' dictionary of 'Drink' objects, along with 'load_inventory' to read menu data from a JSON fil and 'record_history()' to save daily results to a JSON file.
- `algorithm.py` -- Serves as the simulation engine and contains the game's primary algorithm ('simulate_round()'), along with its supporting functions ('create_cafe()', 'pick_event()', 'get_modifiers()', 'calculate_customers()', 'calculate_demand()', 'calculate_reputation()', 'get_rival_results()', 'compare_day()', 'record_day()', and 'determine_winner()').
- `game_data.py` -- Stores the game constants ('STARTING_MONEY', 'TOTAL_DAYS', 'STARTING_REPUTATION', 'BASE_PASSERBY', 'BUY_RATE', 'CUSTOMERS_PER_EMPLOYEE', and 'EMPLOYEE_COST') and stores the daily event system, including 'DailyModifiers', the abstract 'DailyEvent' base class, and its subclasses ('InventoryEvent', 'TrafficEvent', 'WeatherEvent', 'ReputationEvent', and 'NormaldayEvent').
- `main.py` -- Starts and runs the game and runs the command-line menu loop. Handles user input for hiring staff, buying stock, setting drink prices, viewing cafe status, and ending the day (with validation and recovery for invalid inputs or overspending), displays end-of-day summaries, announces the winner after all 5 days, and displays 'matplotlib' bar charts comparing the final earnings and final reputation.
- `inventory.json` -- Stores the menu data for the cafe ('Latte', 'Espresso', 'Ice Coffee', and 'Smoothie'), including each Drink's wholesale cost ('item_cost'), fair 'price_range', 'temperature' category, and base customer 'appeal'.
- `test.py` -- Contains assert tests for the classes and methods in the 'algorithm.py', 'cafe_status.py', 'drinks_class.py', and 'game_data.py' files.
- `test_w_cristian.py` -- Contains pytests and assert tests for the classes and methods in the 'drinks_class.py' and 'cafe_status.py' files.

# Game Descripion: The Daily Grind #####################################################################################

A text based tycoon/simulation game in python. You run a coffee shop for 5 days against a rival cafe. Each day you decide what to stock, what to charge and how many employees to hire, then a daily event (rain, a block party, supply shortage...) changes how customers behave. The simulation works out who shows up, how much you sell, what you earn and how your reputation changes. After 5 days the richer cafe wins.

# Requirements and Setup ###############################################################################################

- Python 3.8 or newer
- Pandas and Matplotlib may be needed

- To set up the game these files must be in one folder and open the terminal in that folder

main.py  algorithm.py  game_data.py  cafe_status.py  drinks_class.py  inventory.json  tests.py 

# launch game
python main.py

# Game Walk Through
- This is an example of a day while playing the game


Day2
---- Daily Event : Supply Shortage ----
Oh no!! Your suppliers latest shipment got robbed, only a part of your stock arrived
1. Buy Products
2. Cafe Status
3. End Day
4. Quit Game
Choose an option: 1
Buy products selected
How many employees would you like to hire? (Min 1)
1

 Latte
Current price: $3.5 (Recommended: $3.50 - $5.00)
Cost per drink: $1.2
How many would you like to buy?
15
How much would you like to sell the drink for? 
3.50

 Espresso
Current price: $2.0 (Recommended: $2.00 - $3.50)
Cost per drink: $0.8
How many would you like to buy?
10
How much would you like to sell the drink for? 
2.0

 Ice Coffee
Current price: $3.0 (Recommended: $3.00 - $4.50)
Cost per drink: $1.0
How many would you like to buy?
10
How much would you like to sell the drink for? 
3.50

 Smoothie
Current price: $4.5 (Recommended: $4.50 - $6.50)
Cost per drink: $1.8
How many would you like to buy?
2 
How much would you like to sell the drink for? 
4.5
Purchases and prices recorded!
1. Buy Products
2. Cafe Status
3. End Day
4. Quit Game
Choose an option: 2

 Your cafe's current stats: 

Money: 311.1
Employees: 1
Reputation: 3.8
Latte - Stock: 0
Price: $3.5
Espresso - Stock: 0
Price: $2.0
Ice Coffee - Stock: 0
Price: $3.0
Smoothie - Stock: 0
Price: $4.5
1. Buy Products
2. Cafe Status
3. End Day
4. Quit Game
Choose an option: 3

Day ended


 Day 2 is over.

 --- Daily Results ---
Customers: 60
Revenue: $ 78.0
Expenses: $ 99.6
Profit: $ -21.6
Remaining Funds: $ 289.5
Reputation:  5.0
Employees:  1

--- Updated Cafe Stats ---

Latte - Stock: 0
Espresso - Stock: 0
Ice Coffee - Stock: 0
Smoothie - Stock: 0

(✿◠‿◠) Press Enter/Return to continue to the next day (✿◠‿◠)! 

- this is what is shown after the end of 5 days

You have completed all five days!

 Your Cafe:
Final Earnings:  103.29999999999998
Final Reputation:  5.0

 Rival Cafe
Final Earnings:  724.75
Final Reputation:  4.7

(*￣Ｏ￣)ノ🥁 To find out who wins, press Enter/Return (*￣Ｏ￣)ノ🥁 ! 

 Final Result
(ㆆ ᴗ ㆆ) Tie; neither cafe wins (ㆆ ᴗ ㆆ)

# Testing #######################################################################################################
1. To run the automated test suite from the repository root directory:
    - Ensure `pytest` is installed by running:
        ```
        python -m pip install -U pytest
        ```
    - Keep `inventory.json` in the repository root (because it is used for the `load_inventory()` tests).
    - Run the tests in your terminal:
        ```
        python -m pytest
        ```
2. Inventory list of tests:
  - test_drink_init: Verifies that Drink attributes initialize properly (name, price, temperature, item_cost, price_range, appeal, stock=0, times_sold=0).
  - test_drink_price_rounding: Verifies that 'Drink.price' rounds to 2 decimal places and raises ValueError/TypeError for zero, negative numbers, booleans, or strings.
  - test_drink_stock_setter: Verifies that 'Drink.restock()' adds to existing stock and rejects negative numbers, floats, booleans, and strings.
  - test_drink_sell_relation_to_stock_and_times_sold: Verifies that 'Drink.sell()' reduces stock, caps sales at available stock when demand exceeds supply, returns 0 when out of stock, and accurately tracks times_sold.
  - test_drink_selling_mechanism: Verifies that 'Drink.sell()' raises ValueError/TypeError for negative numbers, floats, and booleans.
  - test_cafe_status_init_with_inventory_loading: Verifies that 'CafeStatus' converts a list of Drink objects into an inventory dictionary keyed with drink name and initializes 'money', 'employees', 'reputation', and 'history'.
  - test_cafe_status_reputation_setter: Verifies that 'CafeStatus.reputation' rounds to 1 decimal place, stays between 0.0 and 5.0, and raises TypeError for booleans or strings.
  - test_cafe_status_load_inventory: Verifies that load_inventory("inventory.json") populates 'self.inventory' with all 4 expected Drink instances and attributes.
  - test_cafe_status_record_history: Verifies that 'record_history()' appends daily dictionaries to 'self.history' and writes them to a temporary JSON file.
  - check_dailyevents / test_pick_event / test_get_modifiers: Verifies that DailyModifiers equality/formatting, event cycling by day, and modifier updates from 'DailyEvent' subclasses.
  - test_create_cafe: Verifies that 'create_cafe()' initializes starting money (300.0), employees (1), reputation (2.5), and loads all 4 drinks from 'inventory.json'.
  - test_calculate_customers: Verifies customer estimates across reputation range and traffic modifiers.
  - test_calculate_demand: Verifies drink demand on a normal day, during a hot-drink modifier, above fair price range (reduced demand), and below fair price range (increased demand).
  - test_calculate_reputation: Verifies 'reputation' updates based on item pricing and whether total demand is met.
  - test_simulate_round (Primary Algorithm): Verifies a full simulated round (Block Party!) produces exact expected 'Customers', 'Revenue', 'Expenses', 'Profit', 'Money', and 'Reputation'.
  - test_get_rival_results: Verifies the rival cafe's stock orders, midpoint prices, and employee count during a 'Block Party!' event.
  - test_compare_day & test_record_day: Verifies daily winner comparison and the structure of recorded daily result dictionaries.
  - test_determine_winner: Verifies the final winner message when one cafe leads in both money and reputation.
3. Manuel Interaction Test Cases
  - 3.1: Invalid input and recovery
    - Starting conditions -- Start a new game through python main.py using default inventory.json. Day 1 begins with $300.0, 1 employee, and 2.5 reputation. Main menu shows options 1–4.
    - Inputs / Actions -- At the main menu, enter hello, then 9, then 2. Next, enter 1, enter abc for employees (to trigger ValueError), then enter 2 again.
    - Expected Results -- Both hello and 9 are rejected with an invalid choice message and the menu redisplays without advancing the day. Entering abc inside option 1 prints "Invalid input. Please enter valid numbers." and returns to the menu. Entering 2 shows unchanged starting stats (300.0 money, 1 employee, 2.5 reputation, 0 stock).
    - Observed Results --
```
             ~旦_ (^O^ ) Welcome to The Daily Grind ~旦_ (^O^ ) !
       
       Day1
       ---- Daily Event : Normal Day ----
       wow today is so normal isn't it?
       1. Buy Products
       2. Cafe Status
       3. End Day
       4. Quit Game
       Choose an option: abc
       Invalid choice. Please chose a number from 1-4
       1. Buy Products
       2. Cafe Status
       3. End Day
       4. Quit Game
       Choose an option:
```
  - 3.2: Complete gamneplay cycle and ending
     - Starting conditions -- Start a new game through python main.py on Day 1 ($300.0, 1 employee, 2.5 reputation, 0 stock for all drinks).
     - Inputs / Actions -- On each of Days 1–5: choose 1, hire 1 employee, buy 10 of each drink at the default recommended midpoint price (Latte: 4.25, Espresso: 2.75, Ice Coffee: 3.75, Smoothie: 5.50), then choose 3 to end the day and press Enter to advance.
     - Expected Results -- Each day simulates customer sales, displays daily revenue/expenses/profit/reputation/stock, and advances from Day 1 through Day 5. After Day 5 completes, the game prints final earnings and reputation for both cafes, prompts to press Enter, displays the winner message from determine_winner(), and opens two matplotlib bar charts (Final Earnings and Final Reputation) before exiting without starting Day 6.
     - Observed Results --
```
       You have completed all five days!
                    
        Your Cafe:
       Final Earnings:  103.29999999999998
       Final Reputation:  5.0
       
        Rival Cafe
       Final Earnings:  724.75
       Final Reputation:  4.7
```
4. Known Test Failures or Limitations
   - No known test failures or limitations (there are probably thousands of tests that we could've written but they were not obvious to us).






# Core Capabilitites and how to observe them

- Classes & encaptualation -> invalid prices
- Abstract methods -> Daily event can be seen in tests.py 
- Dunder methods -> '__str__' and '__eq__' used in game_data.py can be observed in test.py
- Rival Cafe -> rival section in daily reports


# Original Algorithm

- **Customer Demand**
    - Calculates how many customers will be on a particular day with reputation adjusting the base rate
    - base_rate = BASE_PASSERBY * BUY_RATE * mods.traffic
    
- **Item Demand**
    - Calculates how many customers will purchase items
    - demand = estimated_customers * drink.appeal
    - Drink demand a percentage of the toltal demand of all drinks ex. latte has .35
    - item demand is adjusted based off of daily event modifiers (hot, cold) as well as if the player sets the price within the price range

- **Employee bottleneck**
    - Up to 60 drinks can be sold per employee


# Known Limitations and Incompleate Work

- **Fixed Event Order.** Events follow the same order evey time which can make replayability hard
- **Simple Rival.** The rival uses a fixed strategy and does not react to the player
