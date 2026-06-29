const jwt = require('jsonwebtoken');
const fs = require('fs');
const path = require('path');

// Load secret key from a secure location
const secretKeyPath = path.join(__dirname, '../../config/secret.key');
const secretKey = fs.readFileSync(secretKeyPath, 'utf8');

const tokenExpiration = '1h'; // Token expiration time

// Function to generate a JWT token
function generateToken(user) {
    const payload = {
        sub: user.id,
        name: user.name,
        role: user.role
    };
    return jwt.sign(payload, secretKey, { expiresIn: tokenExpiration });
}

// Middleware to validate JWT token
function validateToken(req, res, next) {
    const token = req.headers['authorization'];
    if (!token) {
        return res.status(401).send('Access Denied: No Token Provided!');
    }
    jwt.verify(token, secretKey, (err, decoded) => {
        if (err) {
            return res.status(401).send('Access Denied: Invalid Token!');
        }
        req.user = decoded;
        next();
    });
}

// Function to renew JWT token
function renewToken(req, res) {
    const token = req.headers['authorization'];
    if (!token) {
        return res.status(401).send('Access Denied: No Token Provided!');
    }
    jwt.verify(token, secretKey, (err, decoded) => {
        if (err) {
            return res.status(401).send('Access Denied: Invalid Token!');
        }
        const newToken = generateToken(decoded);
        res.json({ token: newToken });
    });
}

module.exports = {
    generateToken,
    validateToken,
    renewToken
};