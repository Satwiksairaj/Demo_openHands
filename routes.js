const express = require('express');
const router = express.Router();

// Health check endpoint
router.get('/health', (req, res) => {
  res.json({ status: 'ok' });
});

// Fibonacci calculation endpoint
router.get('/fibonacci/:n', (req, res) => {
  const n = parseInt(req.params.n, 10);
  if (isNaN(n) || n < 0) {
    return res.status(400).json({ error: 'Invalid input, please provide a non-negative integer.' });
  }
  try {
    const result = calculateFibonacci(n);
    res.json({ fibonacci: result });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;