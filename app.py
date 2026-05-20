from flask import Flask, jsonify # Flask is the web server framework, and jsonify converts Python data into JSON, the format expected by browsers.
import sqlite3

# Flask listens for requests from the browser, gets data from the database, and sends it to the browser.

# Browser = customer, Flask = waiter, database = kitchen, HTML page = table where food is served

app = Flask(__name__) # Creates web app. __name__ is a built-in Python variable that tells Flask where your project lives so it can find your files.