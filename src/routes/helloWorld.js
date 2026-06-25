const express = require('express');
const router = express.Router();

/**
 * @api {get} /hello-world 
 * @apiName GetHelloWorld
 * @apiGroup Hello
 *
 * @apiSuccess {String} message A friendly message.
 *
 * @apiSuccessExample {json} Success-Response:
 *     HTTP/1.1 200 OK
 *     {
 *       "message": "Hello, World!"
 *     }
 */
router.get('/hello-world', (req, res) => {
  res.json({ message: 'Hello, World!' });
});

module.exports = router;
