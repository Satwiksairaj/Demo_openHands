from flask import Blueprint, jsonify


def init_routes(app):
    admin_bp = Blueprint('admin', __name__)
    user_bp = Blueprint('user', __name__)

    @admin_bp.route('/admin/dashboard')
    def admin_dashboard():
        return jsonify({'message': 'Welcome to the admin dashboard'})

    @user_bp.route('/user/profile')
    def user_profile():
        return jsonify({'message': 'Welcome to the user profile'})

    app.register_blueprint(admin_bp)
    app.register_blueprint(user_bp)
