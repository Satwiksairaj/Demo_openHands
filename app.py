from flask import Flask, render_template, redirect, url_for, request, flash
from extensions import db, login_manager
from flask_login import login_user, logout_user, login_required, current_user
from models import User, Post
import logging

logging.basicConfig(level=logging.INFO)

def create_app(config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me-in-production"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    login_manager.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        """Home page."""
        posts = Post.query.all()
        return render_template("index.html", posts=posts)

    @app.route("/dashboard")
    @login_required
    def dashboard():
        """User's dashboard."""
        posts = Post.query.filter_by(author_id=current_user.id).all()
        return render_template("dashboard.html", posts=posts)

    @app.route("/post/new", methods=["GET", "POST"])
    @login_required
    def new_post():
        """Create a new post."""
        if request.method == "POST":
            title = request.form.get("title", "").strip()
            body = request.form.get("body", "").strip()
            if not title or not body:
                flash("Title and body are required.", "error")
                return render_template("new_post.html")
            post = Post(title=title, body=body, author_id=current_user.id)
            db.session.add(post)
            db.session.commit()
            flash("Post created successfully!", "success")
            return redirect(url_for("dashboard"))
        return render_template("new_post.html")

    @app.route("/post/<int:id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_post(id):
        """Edit an existing post."""
        post = Post.query.get_or_404(id)
        if post.author_id != current_user.id:
            flash("You do not have permission to edit this post.", "error")
            return redirect(url_for("dashboard"))
        if request.method == "POST":
            post.title = request.form.get("title", "").strip()
            post.body = request.form.get("body", "").strip()
            db.session.commit()
            flash("Post updated successfully!", "success")
            return redirect(url_for("dashboard"))
        return render_template("edit_post.html", post=post)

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
