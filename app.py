from flask import Flask
from extensions import db
from middleware import role_middleware
from routes import init_routes


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
    db.init_app(app)

    # Register middleware
    app.wsgi_app = role_middleware(app.wsgi_app)

    # Initialize routes
    init_routes(app)

    return app
