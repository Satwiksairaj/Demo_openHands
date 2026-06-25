# test_app.py
import pytest
from app import create_app, db
from models import Task

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_create_task(client):
    response = client.post('/tasks', json={
        'title': 'Test Task',
        'description': 'This is a test task',
        'status': 'Pending'
    })
    assert response.status_code == 201


def test_get_tasks(client):
    client.post('/tasks', json={
        'title': 'Test Task',
        'description': 'This is a test task',
        'status': 'Pending'
    })
    response = client.get('/tasks')
    assert response.status_code == 200
    assert len(response.json) == 1


def test_update_task(client):
    client.post('/tasks', json={
        'title': 'Test Task',
        'description': 'This is a test task',
        'status': 'Pending'
    })
    response = client.put('/tasks/1', json={
        'status': 'Completed'
    })
    assert response.status_code == 200
    updated_task = Task.query.get(1)
    assert updated_task.status == 'Completed'
