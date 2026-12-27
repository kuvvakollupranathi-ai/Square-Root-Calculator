import math
import socket
import sqlite3

HOST = "127.0.0.1"   # this computer
PORT = 5000

# connect to the database (the file is created if it does not exist)
db = sqlite3.connect("history.db")
db.execute("""CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY,
    number REAL,
    result REAL,
    time TEXT DEFAULT (datetime('now', 'localtime'))
)""")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:  # TCP socket
    server.bind((HOST, PORT))     # claim the address
    server.listen()               # wait for clients
    print("Server is running...")

    while True:
        conn, addr = server.accept()      # a client connected
        with conn:
            data = conn.recv(1024).decode()
            try:
                number = float(data)
                if not math.isfinite(number):
                    reply = "Error: enter a normal number"
                elif number < 0:
                    reply = "Error: negative numbers have no real square root"
                else:
                    result = math.sqrt(number)
                    # save one row; the ? marks safely fill in the values
                    db.execute("INSERT INTO history (number, result) VALUES (?, ?)",
                               (number, result))
                    db.commit()   # make the change permanent
                    reply = f"Square root of {data} is {result}"
            except ValueError:
                reply = "Error: that is not a number"
            conn.sendall(reply.encode())