const { validateToken } = require('../auth/jwt');

// Middleware to protect routes
function authMiddleware(req, res, next) {
    validateToken(req, res, next);
}

module.exports = authMiddleware;