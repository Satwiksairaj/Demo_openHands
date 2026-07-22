from flask import Flask, render_template, request, redirect, url_for, flash
from extensions import db
from models import Task

def create_app(config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route('/', methods=['GET', 'POST'])
    def index():
        if request.method == 'POST':
            task_content = request.form.get('content')
            if task_content:
                new_task = Task(content=task_content)
                db.session.add(new_task)
                db.session.commit()
                flash('Task added successfully!', 'success')
            return redirect(url_for('index'))

        tasks = Task.query.all()
        return render_template('index.html', tasks=tasks)

    @app.route('/delete/<int:task_id>')
    def delete_task(task_id):
        task_to_delete = Task.query.get_or_404(task_id)
        db.session.delete(task_to_delete)
        db.session.commit()
        flash('Task deleted successfully!', 'success')
        return redirect(url_for('index'))

    return app

app = create_app()
