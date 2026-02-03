from lib.drinks import Drinks


"""
Drinks constructs with an id, name and size, price
"""


def test_drinks_constructs():

    drink = Drinks(1, "Test Name drink", "Test size drink", 4)

    assert drink.id == 1
    assert drink.name == "Test Name drink"
    assert drink.size == "Test size drink"
    assert drink.price == 4



"""
We can format drinks to strings nicely
"""  

def test_drinks_format_nicely():

    drink = Drinks(1, "Test Name drink", "Test size drink", 4)

    assert str(drink) == "Drink(1, Test Name drink, Test size drink, 4)"


    # Try commenting out the `__repr__` method in lib/drinks.py
    # And see what happens when you run this test again.



"""
We can compare two identical drinks
And have them be equal
"""
def test_drinks_are_equal():
    drink1 = Drinks(1, "Test Name drink", "Test size drink", 4)
    drink2 = Drinks(1, "Test Name drink", "Test size drink", 4)
    assert drink1 == drink2
    # Try commenting out the `__eq__` method in lib/artist.py
    # And see what happens when you run this test again.
