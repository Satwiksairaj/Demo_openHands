
import pytest
from app import app, db
from models import Task

@pytest.fixture(scope='module')
def test_client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with app.test_client() as testing_client:
        with app.app_context():
            db.create_all()
            yield testing_client

@pytest.fixture(scope='function')
def init_database():
    db.create_all()
    yield db.session
    db.drop_all()


def test_create_task(test_client, init_database):
    response = test_client.post('/tasks', json={'title': 'Test Task', 'description': 'Test Description', 'status': 'New'})
    assert response.status_code == 201
    assert b'Task created successfully!' in response.data


def test_get_tasks(test_client, init_database):
    test_client.post('/tasks', json={'title': 'Test Task', 'description': 'Test Description', 'status': 'New'})
    response = test_client.get('/tasks')
    assert response.status_code == 200
    assert len(response.get_json()) == 1


def test_update_task_status(test_client, init_database):
    response = test_client.post('/tasks', json={'title': 'Test Task', 'description': 'Test Description', 'status': 'New'})
    task_id = Task.query.first().id
    response = test_client.put(f'/tasks/{task_id}', json={'status': 'Completed'})
    assert response.status_code == 200
    assert b'Task status updated successfully!' in response.data
    task = Task.query.get(task_id)
    assert task.status == 'Completed'
