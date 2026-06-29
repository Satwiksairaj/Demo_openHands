const request = require('supertest');
const express = require('express');
const authRoutes = require('../src/routes/auth');
const protectedRoutes = require('../src/routes/protected');

const app = express();
app.use(express.json());
app.use('/auth', authRoutes);
app.use('/api', protectedRoutes);

describe('JWT Authentication', () => {
    let token;

    it('should login and receive a JWT token', async () => {
        const response = await request(app)
            .post('/auth/login')
            .send({ username: 'user', password: 'password' });
        expect(response.statusCode).toBe(200);
        expect(response.body.token).toBeDefined();
        token = response.body.token;
    });

    it('should access protected route with valid token', async () => {
        const response = await request(app)
            .get('/api/protected')
            .set('Authorization', token);
        expect(response.statusCode).toBe(200);
    });

    it('should not access protected route with invalid token', async () => {
        const response = await request(app)
            .get('/api/protected')
            .set('Authorization', 'invalid-token');
        expect(response.statusCode).toBe(401);
    });

    it('should renew JWT token', async () => {
        const response = await request(app)
            .post('/auth/renew')
            .set('Authorization', token);
        expect(response.statusCode).toBe(200);
        expect(response.body.token).toBeDefined();
    });
});