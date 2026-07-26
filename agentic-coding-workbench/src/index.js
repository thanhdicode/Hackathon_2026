const { listProviders, diagnose, pickBest, chatWithBest } = require('./providers');
const { initWorkspace, generateAgentConfig } = require('./config');
const { launchAgent, launchOllamaStack } = require('./launcher');
const path = require('path');

const HELP = `Agentic Coding Workbench (agentbench)

Usage:
  agentbench init                          Copy .env.example and configs into current directory
  agentbench list                          Show the provider / agent matrix
  agentbench doctor                        Test every configured API key and report status
  agentbench best [type]                   Pick the best available provider (type = speed|longcontext|local)
  agentbench chat "<prompt>"               Send a one-shot chat through the best provider
  agentbench config <agent> [provider]     Generate config for opencode|openhands|cline
  agentbench launch <agent> [provider]     Launch opencode|openhands|ollama-stack
  agentbench help                          Show this message

Examples:
  agentbench doctor
  agentbench best speed
  agentbench chat "Write a Python function that reverses a string"
  agentbench config opencode openrouter
  agentbench launch openhands
`;

function main() {
  const args = process.argv.slice(2);
  const cmd = args[0] || 'help';

  switch (cmd) {
    case 'init':
      initWorkspace();
      break;
    case 'list':
      listProviders();
      break;
    case 'doctor':
      diagnose().catch((e) => { console.error(e.message); process.exit(1); });
      break;
    case 'best':
      pickBest(args[1] || 'speed').then((p) => {
        if (p) console.log(p.name);
        else console.log('none');
      }).catch((e) => { console.error(e.message); process.exit(1); });
      break;
    case 'chat':
      chatWithBest(args.slice(1).join(' ')).catch((e) => { console.error(e.message); process.exit(1); });
      break;
    case 'config':
      generateAgentConfig(args[1], args[2]);
      break;
    case 'launch':
      launchAgent(args[1], args[2]);
      break;
    case 'help':
    default:
      console.log(HELP);
  }
}

module.exports = { main };
