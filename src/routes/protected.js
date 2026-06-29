const express = require('express');
const authMiddleware = require('../middleware/authMiddleware');
const router = express.Router();

// Example of a protected route
router.get('/protected', authMiddleware, (req, res) => {
    res.send(`Hello ${req.user.name}, you have access to this protected route.`);
});

module.exports = router;