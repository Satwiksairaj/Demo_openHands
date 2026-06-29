const express = require('express');
const { generateToken, renewToken } = require('../auth/jwt');
const router = express.Router();

// Mock user login endpoint
router.post('/login', (req, res) => {
    const { username, password } = req.body;
    // Mock user validation
    if (username === 'user' && password === 'password') {
        const user = { id: 1, name: 'John Doe', role: 'user' };
        const token = generateToken(user);
        res.json({ token });
    } else {
        res.status(401).send('Invalid username or password');
    }
});

// Token renewal endpoint
router.post('/renew', renewToken);

module.exports = router;