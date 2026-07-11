
from flask import Flask, jsonify, request
from models import db, Task

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    if not data or not 'title' in data or not 'description' in data or not 'status' in data:
        return jsonify({'error': 'Data should include title, description, and status'}), 400

    new_task = Task(title=data['title'], description=data['description'], status=data['status'])
    db.session.add(new_task)
    db.session.commit()
    return jsonify({'message': 'Task created successfully!'}), 201

@app.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks]), 200

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task_status(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404

    data = request.get_json()
    if not data or not 'status' in data:
        return jsonify({'error': 'Data should include status'}), 400

    task.status = data['status']
    db.session.commit()
    return jsonify({'message': 'Task status updated successfully!'}), 200

if __name__ == '__main__':
    app.run(debug=True)
