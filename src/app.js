const express = require('express');
const helloWorldRouter = require('./routes/helloWorld');

const app = express();

app.use(express.json());
app.use('/api', helloWorldRouter);

module.exports = app;
