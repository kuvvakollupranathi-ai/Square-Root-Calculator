import socket

HOST = "127.0.0.1"   # server address
PORT = 5000          # must match the server

number = input("Enter a number: ").strip()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall((number or " ").encode())   # send request
    print(client.recv(1024).decode())          # show reply