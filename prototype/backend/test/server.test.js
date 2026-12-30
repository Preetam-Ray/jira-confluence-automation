const assert = require('node:assert/strict');
const { once } = require('node:events');
const test = require('node:test');
const { startServer } = require('../src/server');

test('starts the scaffold server without registering product endpoints', async () => {
  const server = startServer(0);

  try {
    await once(server, 'listening');
    const { port } = server.address();
    const baseUrl = `http://127.0.0.1:${port}`;

    const rootResponse = await fetch(`${baseUrl}/`);
    const apiResponse = await fetch(`${baseUrl}/api/`);

    assert.equal(rootResponse.status, 404);
    assert.equal(apiResponse.status, 404);
  } finally {
    const closed = once(server, 'close');
    server.close();
    await closed;
  }
});
