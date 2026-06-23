from flask import Flask
from extensions import db
from middleware import role_required
from routes import admin_routes, user_routes

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
    db.init_app(app)

    # Register routes with role-based access control
    app.register_blueprint(admin_routes, url_prefix='/admin')
    app.register_blueprint(user_routes, url_prefix='/user')

    return app
