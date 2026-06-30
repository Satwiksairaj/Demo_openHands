import unittest
from app import app

class TestApp(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_get_products(self):
        response = self.app.get('/products')
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json, list)
        self.assertGreater(len(response.json), 0)
        self.assertIn('name', response.json[0])
        self.assertIn('price', response.json[0])

    def test_login_success(self):
        response = self.app.post('/login', json={
            'username': 'user1',
            'password': 'password1'
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['message'], 'Login successful')

    def test_login_failure(self):
        response = self.app.post('/login', json={
            'username': 'user1',
            'password': 'wrongpassword'
        })
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json['message'], 'Invalid credentials')

if __name__ == '__main__':
    unittest.main()