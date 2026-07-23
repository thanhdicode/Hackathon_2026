param([ValidateSet('qoder','graphify','pnpm','all')] [string]$Target='all')
if ($Target -in @('qoder','all')) { if (-not (Get-Command qodercli -ErrorAction SilentlyContinue)) { npm install -g @qoder-ai/qodercli }; qodercli --version }
if ($Target -in @('graphify','all')) { if (-not (Get-Command graphify -ErrorAction SilentlyContinue)) { uv tool install graphifyy }; graphify --version }
if ($Target -in @('pnpm','all')) { if (-not (Get-Command pnpm -ErrorAction SilentlyContinue)) { corepack enable; corepack prepare pnpm@latest --activate }; pnpm --version }
