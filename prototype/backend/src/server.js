const express = require('express');
const routes = require('./routes');

function createApp() {
  const app = express();
  app.use('/api', routes);
  return app;
}

function startServer(port = process.env.PORT || 3000) {
  return createApp().listen(port, '127.0.0.1');
}

if (require.main === module) {
  const server = startServer();
  server.on('listening', () => {
    const { port } = server.address();
    console.log(`Exploratory backend listening on http://127.0.0.1:${port}`);
  });
}

module.exports = { createApp, startServer };
