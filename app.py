from lib.database_connection import DatabaseConnection
from lib.drinks_repository import DrinksRepository
from lib.drinks import Drinks

# Create connection
connection = DatabaseConnection()
connection.connect()
connection.seed("seeds/coffee_shop.sql")


# Send this connection into repo

repo = DrinksRepository(connection)

print(repo.all())
print(repo.find(1))

repo.create(Drinks(None, 'Americano', 'Medium', 3))
print(repo.all())

repo.delete(1)
print(repo.all())
