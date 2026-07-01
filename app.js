const express = require('express');
const routes = require('./routes');

const app = express();

// Use the routes defined in routes.js
app.use('/', routes);

module.exports = app;