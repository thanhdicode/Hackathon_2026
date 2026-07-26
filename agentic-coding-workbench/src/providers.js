const fs = require('fs');
const path = require('path');
const { loadEnv } = require('./env');

const PROVIDERS_PATH = path.join(__dirname, '..', 'configs', 'providers.json');

function loadProviders() {
  const raw = fs.readFileSync(PROVIDERS_PATH, 'utf8');
  return JSON.parse(raw);
}

function getProviderEnv(p) {
  const env = loadEnv();
  const key = env[p.envKey];
  return { key, baseUrl: env[p.baseUrlEnv || `${p.name.toUpperCase()}_BASE_URL`] || p.baseUrl };
}

async function testProvider(p) {
  const { key, baseUrl } = getProviderEnv(p);
  if (!key && p.tier !== 'local') return { ok: false, error: 'missing key' };

  try {
    if (p.name === 'google') {
      const url = `${baseUrl}/models?key=${key}`;
      const res = await fetch(url, { method: 'GET' });
      return { ok: res.ok, status: res.status };
    }
    if (p.name === 'ollama') {
      const url = `${baseUrl}/api/tags`;
      const res = await fetch(url, { method: 'GET' });
      return { ok: res.ok, status: res.status };
    }
    const url = `${baseUrl}/models`;
    const res = await fetch(url, {
      method: 'GET',
      headers: { Authorization: `Bearer ${key}` }
    });
    return { ok: res.ok, status: res.status };
  } catch (e) {
    return { ok: false, error: e.message };
  }
}

function listProviders() {
  const { providers, agents } = loadProviders();
  console.log('\n=== Free / low-cost LLM providers ===\n');
  for (const p of providers) {
    const limit = p.rpm > 0 ? `${p.rpm} RPM / ${p.rpd} RPD` : 'unlimited (local)';
    console.log(`  ${p.display.padEnd(22)} ${p.tier.padEnd(12)} ${limit}`);
    console.log(`    Models: ${p.freeModels.join(', ')}`);
    console.log(`    ${p.notes}`);
    console.log();
  }
  console.log('=== Agent launchers ===\n');
  for (const a of agents) {
    console.log(`  ${a.name.padEnd(14)} ${a.description}`);
  }
  console.log();
}

async function diagnose() {
  const { providers } = loadProviders();
  console.log('\n=== Provider health check ===\n');
  for (const p of providers) {
    process.stdout.write(`  ${p.display.padEnd(22)} ... `);
    const { ok, status, error } = await testProvider(p);
    if (ok) {
      console.log(`OK (${status})`);
    } else {
      console.log(`FAIL: ${error || status}`);
    }
  }
  console.log();
}

async function pickBest(type = 'speed') {
  const { providers } = loadProviders();
  const scored = [];
  for (const p of providers) {
    const { ok } = await testProvider(p);
    if (!ok) continue;
    let score = 0;
    if (type === 'speed') {
      score = p.rpm || 1000;
    } else if (type === 'longcontext') {
      score = p.contextK || 128;
    } else if (type === 'local') {
      score = p.tier === 'local' ? 10000 : 0;
    }
    scored.push({ p, score });
  }
  scored.sort((a, b) => b.score - a.score);
  return scored[0]?.p;
}

async function chatWithBest(prompt) {
  if (!prompt || !prompt.trim()) {
    console.error('Usage: agentbench chat "<prompt>"');
    process.exit(1);
  }
  const p = await pickBest('speed');
  if (!p) {
    console.error('No provider is healthy. Run `agentbench doctor`.');
    process.exit(1);
  }
  const { key, baseUrl } = getProviderEnv(p);
  const model = p.freeModels[0];

  if (p.name === 'google') {
    const url = `${baseUrl}/models/${model}:generateContent?key=${key}`;
    const res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }] })
    });
    const data = await res.json();
    const text = data?.candidates?.[0]?.content?.parts?.[0]?.text;
    console.log(`\n[${p.display} / ${model}]\n${text || JSON.stringify(data, null, 2)}\n`);
    return;
  }

  const url = `${baseUrl}/chat/completions`;
  const res = await fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${key}`
    },
    body: JSON.stringify({
      model,
      messages: [{ role: 'user', content: prompt }],
      max_tokens: 512
    })
  });
  const data = await res.json();
  const text = data?.choices?.[0]?.message?.content;
  console.log(`\n[${p.display} / ${model}]\n${text || JSON.stringify(data, null, 2)}\n`);
}

module.exports = { loadProviders, listProviders, diagnose, pickBest, chatWithBest, getProviderEnv };
