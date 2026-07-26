const fs = require('fs');
const path = require('path');
const { loadProviders } = require('./providers');
const { loadEnv } = require('./env');

const ROOT = path.join(__dirname, '..');

function copyTemplate(src, dest) {
  if (!fs.existsSync(dest)) {
    fs.mkdirSync(path.dirname(dest), { recursive: true });
    fs.copyFileSync(src, dest);
    console.log(`Created ${dest}`);
  } else {
    console.log(`Skipped ${dest} (already exists)`);
  }
}

function initWorkspace() {
  const cwd = process.cwd();
  copyTemplate(path.join(ROOT, '.env.example'), path.join(cwd, '.env'));
  copyTemplate(path.join(ROOT, 'configs', 'providers.json'), path.join(cwd, 'agentbench-providers.json'));
  console.log('\nEdit .env and add your API keys, then run `agentbench doctor`.');
}

function generateAgentConfig(agent, providerName) {
  const { providers } = loadProviders();
  const env = loadEnv();
  const p = providers.find((x) => x.name === providerName) || providers[0];
  const key = env[p.envKey] || `YOUR_${p.envKey}`;

  if (agent === 'opencode') {
    const cfg = {
      provider: p.name,
      baseUrl: p.baseUrl,
      apiKey: key,
      model: p.freeModels[0],
      notes: 'Run: opencode auth login or set OPENCODE_CONFIG to this file'
    };
    const out = path.join(process.cwd(), 'agentbench-opencode.json');
    fs.writeFileSync(out, JSON.stringify(cfg, null, 2));
    console.log(`Generated ${out}`);
    return;
  }

  if (agent === 'openhands') {
    const lines = [
      '[llm]',
      `model = "${p.freeModels[0]}"`,
      `api_key = "${key}"`,
      `base_url = "${p.baseUrl}"`,
      `temperature = 0.2`,
      '',
      '[agent]',
      'name = "CodeActAgent"',
      '',
      '[core]',
      'debug = false',
      `max_iterations = 100`,
      ''
    ];
    const out = path.join(process.cwd(), 'agentbench-openhands.toml');
    fs.writeFileSync(out, lines.join('\n'));
    console.log(`Generated ${out}`);
    return;
  }

  if (agent === 'cline') {
    const cfg = {
      apiKey: key,
      apiBaseUrl: p.baseUrl,
      modelId: p.freeModels[0],
      mode: 'act'
    };
    const out = path.join(process.cwd(), 'agentbench-cline.json');
    fs.writeFileSync(out, JSON.stringify(cfg, null, 2));
    console.log(`Generated ${out}`);
    return;
  }

  console.error(`Unknown agent: ${agent}. Choose opencode|openhands|cline.`);
  process.exit(1);
}

module.exports = { initWorkspace, generateAgentConfig };
