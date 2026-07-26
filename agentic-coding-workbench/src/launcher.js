const { spawn, exec } = require('child_process');
const path = require('path');
const { pickBest } = require('./providers');

function run(cmd, args, opts = {}) {
  console.log(`> ${cmd} ${args.join(' ')}`);
  const child = spawn(cmd, args, {
    stdio: 'inherit',
    shell: true,
    ...opts
  });
  return new Promise((resolve, reject) => {
    child.on('close', (code) => {
      if (code === 0) resolve();
      else reject(new Error(`Exited with ${code}`));
    });
  });
}

async function launchAgent(agent, providerName) {
  if (agent === 'opencode') {
    return run('opencode', []);
  }
  if (agent === 'openhands') {
    const compose = path.join(__dirname, '..', 'docker', 'docker-compose.yml');
    return run('docker', ['compose', '-f', compose, 'up', '-d']);
  }
  if (agent === 'ollama-stack') {
    return launchOllamaStack();
  }
  console.error(`Unknown agent: ${agent}. Choose opencode|openhands|ollama-stack.`);
  process.exit(1);
}

async function launchOllamaStack() {
  const compose = path.join(__dirname, '..', 'docker', 'docker-compose.yml');
  return run('docker', ['compose', '-f', compose, '--profile', 'ollama', 'up', '-d']);
}

module.exports = { launchAgent, launchOllamaStack };
