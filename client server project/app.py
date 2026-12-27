
from flask import Flask, request, jsonify, send_file
import socket
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def home():
    return send_file(os.path.join(BASE_DIR, "index.html"))


@app.route("/calculate", methods=["POST"])
def calculate():

    try:
        data = request.get_json()
        number = data.get("number")

        if number is None or str(number).strip() == "":
            return jsonify({"result": "Please enter a number"})

        print("Received number:", number)

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.settimeout(5)
            client.connect(("127.0.0.1", 5000))
            client.sendall(str(number).encode())

            result = client.recv(1024).decode()

        print("Python server response:", result)

        return jsonify({"result": result})

    except ConnectionRefusedError:
        return jsonify({"result": "TCP server is not running on port 5000"})

    except Exception as e:
        print("Flask error:", e)
        return jsonify({"result": "Error: " + str(e)})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
