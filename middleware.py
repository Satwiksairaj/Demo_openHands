from flask import request, abort


def role_middleware(app):
    def middleware(environ, start_response):
        with app.request_context(environ):
            # Extract user role from request headers (for simplicity)
            user_role = request.headers.get('Role')

            # Define role-based access control logic
            if request.path.startswith('/admin') and user_role != 'admin':
                abort(403)  # Forbidden
            elif request.path.startswith('/user') and user_role not in ['admin', 'user']:
                abort(403)  # Forbidden

        return app.wsgi_app(environ, start_response)

    return middleware
