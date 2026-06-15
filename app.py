from flask import Flask, render_template
from extensions import db, login_manager

def create_app(config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    login_manager.init_app(app)

    @app.route('/')
    def home():
        return render_template('index.html')

    with app.app_context():
        db.create_all()
    return app

app = create_app()
