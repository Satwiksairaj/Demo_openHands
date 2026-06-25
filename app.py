# app.py
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
db = SQLAlchemy(app)

from models import Task

def create_app():
    @app.route('/tasks', methods=['POST'])
    def create_task():
        data = request.json
        new_task = Task(title=data['title'], description=data['description'], status=data['status'])
        db.session.add(new_task)
        db.session.commit()
        return jsonify({'message': 'task created'}), 201

    @app.route('/tasks', methods=['GET'])
    def get_tasks():
        tasks = Task.query.all()
        return jsonify([task.to_dict() for task in tasks]), 200

    @app.route('/tasks/<int:task_id>', methods=['PUT'])
    def update_task(task_id):
        task = Task.query.get_or_404(task_id)
        data = request.json
        task.status = data.get('status', task.status)
        db.session.commit()
        return jsonify({'message': 'task updated'}), 200

    return app

if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)
