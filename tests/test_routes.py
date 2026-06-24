import pytest
from app import create_app


def test_admin_dashboard(client):
    response = client.get('/admin/dashboard', headers={'Role': 'admin'})
    assert response.status_code == 200
    assert response.json['message'] == 'Welcome to the admin dashboard'


def test_user_profile(client):
    response = client.get('/user/profile', headers={'Role': 'user'})
    assert response.status_code == 200
    assert response.json['message'] == 'Welcome to the user profile'


@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
