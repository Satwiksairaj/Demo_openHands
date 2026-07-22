def test_index_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Task List' in response.data

def test_add_task(client):
    response = client.post('/', data={'content': 'Test Task'}, follow_redirects=True)
    assert response.status_code == 200
    assert b'Test Task' in response.data
    assert b'Task added successfully!' in response.data

def test_delete_task(client):
    client.post('/', data={'content': 'Task to Delete'}, follow_redirects=True)
    response = client.get('/')
    assert b'Task to Delete' in response.data

    # Assuming the task to delete is the first one
    task_id = 1
    response = client.get(f'/delete/{task_id}', follow_redirects=True)
    assert response.status_code == 200
    assert b'Task to Delete' not in response.data
    assert b'Task deleted successfully!' in response.data
