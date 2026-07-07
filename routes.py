from flask import Blueprint, jsonify, request
from models import Product, User
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# Create a new Flask Blueprint
routes = Blueprint('routes', __name__)

# Setup the database engine and session
engine = create_engine('sqlite:///app.db')
Session = sessionmaker(bind=engine)
session = Session()

# Route for product catalog
@routes.route('/products', methods=['GET'])
def get_products():
    products = session.query(Product).all()
    products_list = [{"id": product.id, "name": product.name, "price": product.price} for product in products]
    return jsonify(products_list)

# Route for user authentication
@routes.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = session.query(User).filter_by(username=username, password=password).first()
    if user:
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401