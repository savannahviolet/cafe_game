import os
import json
import pytest
from drinks_class import Drink
from cafe_status import CafeStatus


### Drinks Class Tests:     #######################################################
def test_drink_init():
    """Verify Drink attributes, getter-only"""
    latte = Drink(
        name="Latte",
        price=4.25,
        temperature="hot",
        item_cost=1.20,
        price_range=(3.50, 5.00),
        appeal=0.35,
    )
    
    assert latte.name == "Latte"
    assert latte.price == 4.25
    assert latte.temperature == "hot"
    assert latte.item_cost == 1.20
    assert latte.price_range == (3.50, 5.00)
    assert latte.appeal == 0.35
    assert latte.stock == 0
    assert latte.times_sold == 0
    
    with pytest.raises(AttributeError):
        latte.name = "Espresso"
        
        
def test_drink_price_rounding():
    """Verify that price is rounded to 2 decimal places"""
    drink = Drink("Espresso", 2.50, "hot", 0.80, (2.00, 3.50), 0.25)
    
    drink.price = 3.456
    assert drink.price == 3.46
    
    with pytest.raises(ValueError):
        drink.price = 0
    with pytest.raises(ValueError):
        drink.price = -1.50
    with pytest.raises(TypeError):
        drink.price = True
    with pytest.raises(TypeError):
        drink.price = "3.50"
        
def test_drink_stock_setter():
    """Verify that stock can be set and raises errors for invalid values"""
    drink = Drink("Iced Coffee", 3.75, "cold", 1.00, (3.00, 4.50), 0.25, stock=5)
    
    drink.restock(10)
    assert drink.stock == 15
    
    drink.restock(0)
    assert drink.stock == 15  # Stock should be unchanged because it should not rewrite the stock to 0.
    
    with pytest.raises(ValueError):
        drink.restock(-3)
    with pytest.raises(TypeError):
        drink.restock(2.5)
    with pytest.raises(TypeError):
        drink.restock(False)
    with pytest.raises(TypeError):
        drink.restock("5")
    with pytest.raises(ValueError):
        drink.stock = -1

def test_drink_sell_relation_to_stock_and_times_sold():
    """Verify that selling a drink decreases stock, caps at the stock amount, and increases times_sold."""
    smoothie = Drink("Smoothie", 5.50, "cold", 1.80, (4.50, 6.50), 0.15, stock=12)
    
    sold_first = smoothie.sell(7) # Selling when demand is less than stock.
    assert sold_first == 7
    assert smoothie.stock == 5
    assert smoothie.times_sold == 7

    sold_second = smoothie.sell(20) # Selling when high demand exceeds remaining stock.
    assert sold_second == 5
    assert smoothie.stock == 0
    assert smoothie.times_sold == 12 # Times_sold should max out at 12 (the original stock amount). 

    sold_third = smoothie.sell(4) # Selling when out of stock.
    assert sold_third == 0
    assert smoothie.stock == 0
    assert smoothie.times_sold == 12 # Times_sold should not increase.
    
def test_drink_selling_mechanism():
    """Verify that sell() rejects negative numbers, floats, and booleans."""
    drink = Drink("Latte", 4.25, "hot", 1.20, (3.50, 5.00), 0.35, stock=10)

    with pytest.raises(ValueError):
        drink.sell(-2)
    with pytest.raises(TypeError):
        drink.sell(3.5)
    with pytest.raises(TypeError):
        drink.sell(True)
######################################################################################
### Cafe Status Tests:     ###########################################################
def test_cafe_status_init_with_inventory_loading():
    """Verify that CafeStatus an inventory list into a dictionary of Drink objects."""
    latte = Drink("Latte", 4.25, "hot", 1.20, (3.50, 5.00), 0.35)
    espresso = Drink("Espresso", 2.75, "hot", 0.80, (2.00, 3.50), 0.25)
    
    cafe = CafeStatus(money=300.0, inventory=[latte, espresso], employees=1, reputation=2.5)
    
    assert cafe.money == 300.0
    assert cafe.employees == 1
    assert cafe.reputation == 2.5
    assert cafe.history == []
    assert set(cafe.inventory.keys()) == {"Latte", "Espresso"}
    assert cafe.inventory["Latte"] is latte
    assert cafe.inventory["Espresso"] is espresso
    
def test_cafe_status_reputation_setter():
    """Verify that reputation is set between 0.0 and 5.0, rounded to 1 decimal place. Checks reputation type."""
    cafe = CafeStatus(money=200.0)
    
    cafe.reputation = 4.6767
    assert cafe.reputation == 4.7
    
    cafe.reputation = 6.76767
    assert cafe.reputation == 5.0
    
    cafe.reputation = -2.3
    assert cafe.reputation == 0.0
    
    cafe.reputation = 3.14
    assert cafe.reputation == 3.1
    
    with pytest.raises(TypeError):
        cafe.reputation = True
    with pytest.raises(TypeError):
        cafe.reputation = "3.0"
        
def test_cafe_status_load_inventory():
    """Verifies that load_inventory reads inventory.json and populates the inventory withDrink objects."""
    cafe = CafeStatus(money=300.0, employees=1)
    cafe.load_inventory("inventory.json")

    assert len(cafe.inventory) == 4
    assert set(cafe.inventory.keys()) == {"Latte", "Espresso", "Ice Coffee", "Smoothie"}

    latte = cafe.inventory["Latte"]
    assert isinstance(latte, Drink)
    assert latte.price == 4.25
    assert latte.cost == 1.20
    assert latte.temperature == "hot"
    assert latte.price_range == (3.50, 5.00)
    assert latte.appeal == 0.35
    assert latte.stock == 0

def test_cafe_status_record_history():
    """Verifies that record_history appends daily entries to the history list and saves them to a JSON file."""
    test_filename = "test_history.json"
    cafe = CafeStatus(money=300.0, employees=1)
    
    day_1 = {"Day": 1, "Event": "Normal Day", "Player's profit": 49.0}
    day_2 = {"Day": 2, "Event": "Supply Shortage", "Player's profit": 30.0}
    
    cafe.record_history(day_1, filepath=test_filename)
    cafe.record_history(day_2, filepath=test_filename)
    
    assert len(cafe.history) == 2
    
    with open(test_filename, "r") as file_connection:
        saved_history = json.load(file_connection)
    
    assert len(saved_history) == 2
    assert saved_history[0]["Event"] == "Normal Day"
    assert saved_history[1]["Event"] == "Supply Shortage"
    assert saved_history[0]["Player's profit"] == 49.0
    assert saved_history[1]["Player's profit"] == 30.0
    assert saved_history[0]["Day"] == 1
    assert saved_history[1]["Day"] == 2
    
    if os.path.exists(test_filename):
        os.remove(test_filename)  # Clean up test file after verification because I don't want these on my computer.





######################################################################################