import sqlite3 # Lets Python talk to SQLite DB

conn = sqlite3.connect('flightdata.db')
c = conn.cursor() # con is like a phone line, and the cursor is like the person on the other end of the call. c is used to send SQL commands.

# Autoincrement assigns flight IDs automatically
# Not null = Required field

c.execute('''CREATE TABLE IF NOT EXISTS flights (
id                      INTEGER PRIMARY KEY AUTOINCREMENT,
airline                 TEXT NOT NULL,
flight                  TEXT NOT NULL,
arriving_from           TEXT NOT NULL,
scheduled_arrival       TEXT NOT NULL,
status                  TEXT NOT NULL);
''')

c.execute('''INSERT INTO flights(airline,flight,arriving_from,scheduled_arrival,status) 
VALUES
    ('DigitalCitys Airlines', 'DC 1337', 'Las Vegas', '09:55', 'LANDED'),
    ('DigitalCitys Airlines', 'DC 2040', 'Chicago', '09:55', 'LANDED'),
    ('DigitalCitys Airlines', 'DC 2026', 'Los Angeles', '12:00', 'DELAYED'),
    ('DigitalCitys Airlines', 'DC 2006', 'London', '15:00', 'CANCELLED');
''')

conn.commit() # This is how inserts save to file
conn.close()
print('Database created successfully')