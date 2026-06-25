const request = require('supertest');
const app = require('../../src/app');

describe('GET /api/hello-world', () => {
  it('should return a JSON object with "Hello, World!" message', async () => {
    const response = await request(app).get('/api/hello-world');
    expect(response.statusCode).toBe(200);
    expect(response.body).toEqual({ message: 'Hello, World!' });
  });
});
