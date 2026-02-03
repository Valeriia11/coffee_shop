-- The job of this file is to reset all of our important database tables.
-- And add any data that is needed for the tests to run.
-- This is so that our tests, and application, are always operating from a fresh
-- database state, and that tests don't interfere with each other.

-- First, we must delete (drop) all our tables
--
-- Name: drinks; Type: TABLE; Schema: public; Owner: vrutkovska
--

DROP TABLE IF EXISTS drinks;
DROP SEQUENCE IF EXISTS drinks_id_seq;
DROP TABLE IF EXISTS drinks;
DROP SEQUENCE IF EXISTS drinks_id_seq;


-- Then, we recreate them
CREATE SEQUENCE IF NOT EXISTS drinks_id_seq;

CREATE TABLE drinks (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    size VARCHAR(255),
    price INTEGER
);

-- Finally, we add any records that are needed for the tests to run


INSERT INTO drinks (name, size, price) VALUES ('Latte',	'Small', 4);
INSERT INTO drinks (name, size, price) VALUES ('Cappucinno', 'Medium', 5);
INSERT INTO drinks (name, size, price)VALUES ('Espresso', 'Single',	3);
INSERT INTO drinks (name, size, price) VALUES ('Flat White', 'Large', 6);
INSERT INTO drinks (name, size, price) VALUES ('Matcha Latte', 'Small', 7);

--



