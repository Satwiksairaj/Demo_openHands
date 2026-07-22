import pytest
from app import create_app


def test_admin_access_denied(client):
    response = client.get('/admin/dashboard', headers={'Role': 'user'})
    assert response.status_code == 403


def test_admin_access_granted(client):
    response = client.get('/admin/dashboard', headers={'Role': 'admin'})
    assert response.status_code == 200


def test_user_access_granted(client):
    response = client.get('/user/profile', headers={'Role': 'user'})
    assert response.status_code == 200


def test_user_access_denied(client):
    response = client.get('/user/profile', headers={'Role': 'guest'})
    assert response.status_code == 403


@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
