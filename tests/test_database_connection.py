# This is an example of how to use the DatabaseConnection class

"""
When I seed the database
I get some records back 

"""


def test_database_connection(db_connection):
    # Seed the database with some test data
    db_connection.seed("seeds/database_connection.sql")

    # Insert a new drink
    db_connection.execute("INSERT INTO test_table (name, size, price) VALUES (%s, %s, %s)", ["second_drink", "medium", 6])

    # Retrieve all drinks
    result = db_connection.execute("SELECT * FROM test_table")

    # Assert that the results are what we expect
    assert result == [
        {"id": 1, "name": "first_drink", "size": "small", "price": 2},
        {"id": 2, "name": "second_drink", "size": "medium", "price": 6},
    ]

