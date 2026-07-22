def test_home_page(client):
    """Test that the home page loads correctly."""
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome to Note Taking App" in response.data

def test_register_login_logout_flow(client):
    """Test user registration, login, and logout flow."""
    # Register a new user
    response = client.post("/register", data={
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "password123"
    }, follow_redirects=True)
    assert b"Account created! Please log in." in response.data

    # Login with the new user
    response = client.post("/login", data={
        "username": "testuser",
        "password": "password123"
    }, follow_redirects=True)
    assert b"Welcome back, testuser!" in response.data

    # Logout
    response = client.get("/logout", follow_redirects=True)
    assert b"You have been logged out." in response.data
