from lib.drinks_repository import DrinksRepository
from lib.drinks import Drinks

def test_all(db_connection):

    db_connection.seed("seeds/coffee_shop.sql") # Seed our database with some test data
    

    drinks_repository = DrinksRepository(db_connection)  # Create a new DrinksRepository


    result = drinks_repository.all() # Get all drinks

    assert result == [
                    Drinks(1, 'Latte', 'Small', 4),
                    Drinks(2, 'Cappucinno', 'Medium', 5), 
                    Drinks(3, 'Espresso', 'Single', 3), 
                    Drinks(4, 'Flat White', 'Large', 6), 
                    Drinks(5, 'Matcha Latte', 'Small', 7)
                    ]

def test_find(db_connection):

    db_connection.seed("seeds/coffee_shop.sql") # Seed our database with some test data
    

    drinks_repository = DrinksRepository(db_connection)  # Create a new DrinksRepository

    result = drinks_repository.find(1)

    assert result == Drinks(1, 'Latte', 'Small', 4)
                    

def test_create(db_connection):    

    db_connection.seed("seeds/coffee_shop.sql") # Seed our database with some test data
    
    drinks_repository = DrinksRepository(db_connection)      # Create a new DrinksRepository      

    result = drinks_repository.create(Drinks(None, 'Americano', 'Medium', 3))

    assert result == None

    assert drinks_repository.all() == [
                    Drinks(1, 'Latte', 'Small', 4),
                    Drinks(2, 'Cappucinno', 'Medium', 5), 
                    Drinks(3, 'Espresso', 'Single', 3), 
                    Drinks(4, 'Flat White', 'Large', 6), 
                    Drinks(5, 'Matcha Latte', 'Small', 7),
                    Drinks(6, 'Americano', 'Medium', 3)
                    ]


def test_delete(db_connection):
    db_connection.seed("seeds/coffee_shop.sql") # Seed our database with some test data
    
    drinks_repository = DrinksRepository(db_connection)      # Create a new DrinksRepository      

    drinks_repository.delete(6)
    result = drinks_repository.all()

    assert result == [
                    Drinks(1, 'Latte', 'Small', 4),
                    Drinks(2, 'Cappucinno', 'Medium', 5), 
                    Drinks(3, 'Espresso', 'Single', 3), 
                    Drinks(4, 'Flat White', 'Large', 6), 
                    Drinks(5, 'Matcha Latte', 'Small', 7)
    ]