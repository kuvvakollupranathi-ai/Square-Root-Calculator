import sqlite3

db = sqlite3.connect("history.db")
for row in db.execute("SELECT id, number, result, time FROM history"):
    print(row)
db.close()