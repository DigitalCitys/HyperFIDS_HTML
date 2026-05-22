from flask import Flask, jsonify, render_template # Flask is the web server framework, and jsonify converts Python data into JSON, the format expected by browsers.
import sqlite3

# Flask listens for requests from the browser, gets data from the database, and sends it to the browser.

# Browser = customer, Flask = waiter, database = kitchen, HTML page = table where food is served

app = Flask(__name__) # Creates web app. __name__ is a built-in Python variable that tells Flask where your project lives so it can find your files.

# A route is a URL that Flask listens for. When the browser visits the URL, Flask runs a function.

def connect_db(db, sqlcommand):
    conn = sqlite3.connect(db)  # Connects to the database
    conn.row_factory = sqlite3.Row  # Makes each DB row behave like a dictionary so that we can convert the data to JSON.
    c = conn.cursor()  # Cursor is like the other person on the end of a telephone call, but they provide data.
    c.execute(sqlcommand)  # execute executes the SQL command to get all rows
    table = c.fetchall()  # Fetchall retrieves all rows returned by the query
    conn.close()  # Ends connection
    return jsonify([dict(r) for r in table])  # Converts rows to JSON and sends them to the browser

@app.route('/api/flights')
def get_flight_data():
    try:
        rows = connect_db('flightdata.db', 'SELECT * FROM flights')
        return rows
    except Exception as e:
        return jsonify({'error': 'Could not retrieve flight data', 'details': str(e)}), 500

@app.route('/')
def index():
    return render_template('arrivals.html')

if __name__ == '__main__': # Makes it so that the server only runs if the file is launched directly, not if it gets imported by something else
    app.run(debug=True) # debug=True means that Flask handles errors by showing the error.