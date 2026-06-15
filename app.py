from flask import Flask, render_template, redirect, url_for, request, flash, abort
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db, login_manager
from models import User, Note
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me-in-production"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    login_manager.init_app(app)

    with app.app_context():
        db.create_all()

    def admin_required(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated or current_user.role != "admin":
                abort(403)
            return f(*args, **kwargs)
        return decorated_function

    @app.route("/")
    def index():
        """Home page displaying app features."""
        return render_template("index.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        """Register a new user account."""
        if current_user.is_authenticated:
            return redirect(url_for("index"))
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "")
            if not username or not email or not password:
                flash("All fields are required.", "error")
                return render_template("register.html")
            if len(password) < 6:
                flash("Password must be at least 6 characters.", "error")
                return render_template("register.html")
            if User.query.filter_by(username=username).first():
                flash("Username already taken.", "error")
                return render_template("register.html")
            if User.query.filter_by(email=email).first():
                flash("Email already registered.", "error")
                return render_template("register.html")
            try:
                user = User(username=username, email=email)
                user.set_password(password)
                db.session.add(user)
                db.session.commit()
                flash("Account created! Please log in.", "success")
                return redirect(url_for("login"))
            except Exception as e:
                db.session.rollback()
                app.logger.error("Registration error: %s", e)
                flash("Registration failed. Please try again.", "error")
        return render_template("register.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        """Log in an existing user."""
        if current_user.is_authenticated:
            return redirect(url_for("index"))
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            if not username or not password:
                flash("Username and password are required.", "error")
                return render_template("login.html")
            user = User.query.filter_by(username=username).first()
            if user and user.check_password(password):
                login_user(user, remember=True)
                next_page = request.args.get("next")
                flash(f"Welcome back, {user.username}!", "success")
                return redirect(next_page or url_for("index"))
            flash("Invalid username or password.", "error")
        return render_template("login.html")

    @app.route("/logout")
    @login_required
    def logout():
        """Log out the current user."""
        logout_user()
        flash("You have been logged out.", "info")
        return redirect(url_for("login"))

    @app.route("/notes", methods=["GET", "POST"])
    @login_required
    def notes():
        """Display and manage user's notes."""
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            content = request.form.get("content", "").strip()
            if not title or not content:
                flash("Title and content are required.", "error")
            else:
                try:
                    note = Note(title=title, content=content, user_id=current_user.id)
                    db.session.add(note)
                    db.session.commit()
                    flash("Note created successfully.", "success")
                except Exception as e:
                    db.session.rollback()
                    app.logger.error("Error creating note: %s", e)
                    flash("Failed to create note. Please try again.", "error")
        user_notes = Note.query.filter_by(user_id=current_user.id).all()
        return render_template("notes.html", notes=user_notes)

    @app.route("/notes/<int:note_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_note(note_id):
        """Edit an existing note."""
        note = db.session.get(Note, note_id)
        if note is None or note.user_id != current_user.id:
            abort(403)
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            content = request.form.get("content", "").strip()
            if not title or not content:
                flash("Title and content are required.", "error")
            else:
                try:
                    note.title = title
                    note.content = content
                    db.session.commit()
                    flash("Note updated successfully.", "success")
                    return redirect(url_for("notes"))
                except Exception as e:
                    db.session.rollback()
                    app.logger.error("Error updating note: %s", e)
                    flash("Failed to update note. Please try again.", "error")
        return render_template("edit_note.html", note=note)

    @app.route("/notes/<int:note_id>/delete", methods=["POST"])
    @login_required
    def delete_note(note_id):
        """Delete a user's note."""
        note = db.session.get(Note, note_id)
        if note is None or note.user_id != current_user.id:
            abort(403)
        try:
            db.session.delete(note)
            db.session.commit()
            flash("Note deleted successfully.", "success")
        except Exception as e:
            db.session.rollback()
            app.logger.error("Error deleting note: %s", e)
            flash("Failed to delete note. Please try again.", "error")
        return redirect(url_for("notes"))

    @app.route("/admin", methods=["GET"])
    @login_required
    @admin_required
    def admin():
        """Admin view to manage all notes."""
        all_notes = Note.query.all()
        return render_template("admin.html", notes=all_notes)

    @app.route("/admin/notes/<int:note_id>/delete", methods=["POST"])
    @login_required
    @admin_required
    def admin_delete_note(note_id):
        """Admin deletes any note."""
        note = db.session.get(Note, note_id)
        if note is None:
            abort(404)
        try:
            db.session.delete(note)
            db.session.commit()
            flash("Note deleted successfully.", "success")
        except Exception as e:
            db.session.rollback()
            app.logger.error("Error deleting note: %s", e)
            flash("Failed to delete note. Please try again.", "error")
        return redirect(url_for("admin"))

    @app.errorhandler(403)
    def forbidden(e):
        return render_template("403.html"), 403

    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        app.logger.error("Server error: %s", e)
        return render_template("500.html"), 500

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
