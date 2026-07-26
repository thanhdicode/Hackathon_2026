Write-Host "Installing agentic-coding-workbench CLI..."
npm install -g .\n
Write-Host "Initializing workspace..."
agentbench init

Write-Host "Done. Edit .env, then run: agentbench doctor"
