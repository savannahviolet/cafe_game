# file for creating tests for code.
# WE Need to be testing our code, is part of the grade

# testing daily events from game_data.py
from game_data import daily_events, DailyModifiers

from algorithm import calculate_customers, calculate_demand, create_cafe

from cafe_status import CafeStatus

from drinks_class import Drink

from algorithm import compare_day

from algorithm import pick_event

from algorithm import record_day

from algorithm import determine_winner

from algorithm import write_results

from algorithm import json

from algorithm import calculate_reputation 


def check_dailyevents():

    for event in daily_events:
        mods = DailyModifiers()
        print(event) # testing __str__
        print(" before:", mods) # testing __repr__
        event.apply_modifiers(mods) # testing valueing update
        print(" after:", mods)
        if event.name == "Normal Day":
            assert mods == DailyModifiers()
        else:
            assert mods != DailyModifiers()
        print()

    # testing __eq__
    assert DailyModifiers() == DailyModifiers()
    assert DailyModifiers(traffic=1.5) != DailyModifiers()
    assert DailyModifiers() != 5
    print("Daily Events: all checks passed") 

def test_create_cafe():

    cafe = create_cafe()

    assert cafe.money == 300.0
    assert cafe.employees == 1
    assert cafe.reputation == 2.5
    assert len(cafe.inventory) == 4 

    print("create_cafe passed")

def test_pick_event():
    assert pick_event(1) == daily_events[0]
    assert pick_event(2) == daily_events[1]
    assert pick_event(len(daily_events)+1) == daily_events[0]

    print("pick_event passed")


def test_calculate_customers():
    assert calculate_customers(2.5, DailyModifiers()) == 90
    assert calculate_customers(2.5, DailyModifiers(traffic=1.5)) == 135
    assert calculate_customers(4.5, DailyModifiers()) == 110
    assert calculate_customers(0.5, DailyModifiers()) == 70

    print("calculate_customers passed")

def test_compare_day():
    player = {"Profit": 100, "Reputation": 3.5}
    rival = {"Profit": 50, "Reputation" : 2.5}

    assert compare_day(player, rival) == "Player is winning"

    print("compare_day passed")

def test_record_day():
    event = daily_events[0]
    player_results = {"Profit": 200, "Reputation": 3.5, "Money": 500, "Customers": 50}
    rival_results = {"Profit": 100, "Reputation": 2.5, "Money": 400, "Customers": 40}
    recorded = record_day(1, event, player_results, rival_results)

    assert recorded["Day"] == 1
    assert recorded["Event"] == "Normal Day"
    assert recorded["Player's profit"] == 200
    assert recorded["Rival's profit"] == 100
    assert recorded["Player's reputation"] == 3.5
    assert recorded["Rival's reputation"] == 2.5
    assert recorded["Results"] == "Player is winning"

    print("record_day passed")

# create test for demand
def test_calculate_demand():

    latte = Drink("Latte", 4.25, "hot", 1.20, (3.50, 5.00), 0.35) # once inventory and cafe_status is compleate replace to use them
    mods = DailyModifiers()

    assert calculate_demand(latte, mods, 90) == 31  # fair price on a normal day
    assert calculate_demand(latte, DailyModifiers(hot=1.5), 90) == 47 # cold day boosts hot drinks

    latte.price = 6.00
    assert calculate_demand(latte, mods, 90) == 23 # above the fair range 

    latte.price = 3.00
    assert calculate_demand(latte, mods, 90) == 34 # belove the fair range

    print("calculate demand passed")

def test_calculate_reputation():
    cafe = create_cafe()

    result = calculate_reputation(cafe,{"Espresso": 15}, {"Espresso": 15}) 

    assert round(result, 1) == 5.3 
    print("calculate_reputation passed")


def test_determine_winner():
    player_cafe = CafeStatus(money = 1200, reputation = 4.5)
    rival_cafe = CafeStatus(money = 100, reputation = 4.0)

    result = determine_winner(player_cafe, rival_cafe)
    assert result == "The player's cafe has won!"

    print("determine_winner passed")

def test_write_results():
    sample_results = [{
        "Day": 1, 
        "Event": "Normal Day", 
        "Player's profit": 200, 
        "Rival's profit": 100,
        "Player's reputation": 3.5,
        "Rival's reputation": 2.5,
        "Results": "Player is winning"
        }]

    write_results(sample_results)
    with open("cafe_results.json", "r") as r_file:
        read_data = json.load(r_file) #reads the data from cafe_results.json

    assert read_data == sample_results #check if data in the file matches what was entered. 

    print("write_results passed")



if __name__ == "__main__":
    check_dailyevents()
    test_create_cafe()
    test_pick_event()
    test_calculate_customers()
    test_compare_day()
    test_record_day()
    test_calculate_demand()
    test_calculate_reputation()
    test_determine_winner()
    test_write_results()






