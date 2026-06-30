from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data for products and users
products = [
    {"id": 1, "name": "Laptop", "price": 999.99},
    {"id": 2, "name": "Smartphone", "price": 499.99},
    {"id": 3, "name": "Tablet", "price": 299.99}
]

users = {
    "user1": "password1",
    "user2": "password2"
}

# Route for product catalog
@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(products)

# Route for user authentication
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username in users and users[username] == password:
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(debug=True)