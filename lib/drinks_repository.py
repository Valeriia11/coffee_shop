from lib.drinks import Drinks

class DrinksRepository:

    # We initialise with a database connection
    def __init__(self, connection):
        self._connection = connection

        # Retrieve all drinks
    def all(self):
        rows = self._connection.execute('SELECT * from drinks')
        drinks = []
        for row in rows:
            item = Drinks(row["id"], row["name"], row["size"], row["price"])
            drinks.append(item)
        return drinks

    # Find a single drink by their id
    def find(self, drinks_id):
        rows = self._connection.execute(
            'SELECT * from drinks WHERE id = %s', [drinks_id])
        row = rows[0]
        return Drinks(row["id"], row["name"], row["size"], row["price"])

    # Create a new drink
    # Do you want to get its id back? Look into RETURNING id;
    def create(self, drink):
        self._connection.execute('INSERT INTO drinks (name, size, price) VALUES (%s, %s, %s)', [
        drink.name, drink.size, drink.price])
        return None

    # Delete an drink by their id
    def delete(self, drinks_id):
        self._connection.execute(
            'DELETE FROM drinks WHERE id = %s', [drinks_id])
        return None
    