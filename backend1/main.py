from flask import Flask, jsonify
import socket

app = Flask(__name__)

SERVER_NAME = "Server 1 - TokoKita"

PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 12000000},
    {"id": 2, "name": "Mouse", "price": 150000},
    {"id": 3, "name": "Keyboard", "price": 350000},
    {"id": 4, "name": "Monitor", "price": 3500000},
    {"id": 5, "name": "Headset", "price": 500000},
]

@app.route("/")
def index():
    return jsonify({
        "server": SERVER_NAME,
        "hostname": socket.gethostname(),
        "message": f"Selamat datang di {SERVER_NAME}!"
    })

@app.route("/products")
def products():
    return jsonify({
        "server": SERVER_NAME,
        "hostname": socket.gethostname(),
        "total": len(PRODUCTS),
        "products": PRODUCTS
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
