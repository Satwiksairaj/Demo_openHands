from flask import Blueprint
from middleware import role_required

admin_routes = Blueprint('admin', __name__)
user_routes = Blueprint('user', __name__)

@admin_routes.route('/dashboard')
@role_required('admin')
def admin_dashboard():
    return "Admin Dashboard"

@user_routes.route('/profile')
@role_required('user')
def user_profile():
    return "User Profile"
