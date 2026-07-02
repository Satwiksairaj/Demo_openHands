const express = require('express');
const routes = require('./routes');
const { calculateFibonacci } = require('./utils/fibonacci');

const app = express();
const PORT = process.env.PORT || 3000;

// Use the routes defined in routes.js

// Middleware to attach the calculateFibonacci function to the request
app.use((req, res, next) => {
  req.calculateFibonacci = calculateFibonacci;
  next();
});
app.use('/', routes);

// Start the server
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});

module.exports = app;