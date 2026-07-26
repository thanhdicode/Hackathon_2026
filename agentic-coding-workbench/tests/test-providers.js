const { loadProviders, getProviderEnv } = require('../src/providers');
const assert = require('assert');

function testLoad() {
  const { providers, agents } = loadProviders();
  assert(Array.isArray(providers) && providers.length > 0, 'providers list empty');
  assert(Array.isArray(agents) && agents.length > 0, 'agents list empty');
  for (const p of providers) {
    assert(p.name && p.display && p.baseUrl && p.envKey, `provider ${p.name} missing fields`);
  }
  console.log('Provider config loaded OK:', providers.length, 'providers,', agents.length, 'agents');
}

function testEnvLoad() {
  const { loadEnv } = require('../src/env');
  const env = loadEnv();
  assert(typeof env === 'object');
  console.log('Env loader OK');
}

testEnvLoad();
testLoad();
