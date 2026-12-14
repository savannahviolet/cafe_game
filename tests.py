# file for creating tests for code.
# WE Need to be testing our code, is part of the grade

# testing daily events from game_data.py
from game_data import daily_events, DailyModifiers

from algorithm import create_cafe

from algorithm import calculate_customers

from algorithm import compare_day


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


if __name__ == "__main__":
    check_dailyevents()
    test_create_cafe()
    test_calculate_customers()
    test_compare_day()








