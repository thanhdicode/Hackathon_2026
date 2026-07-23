if (-not (Get-Command qodercli -ErrorAction SilentlyContinue)) { throw 'qodercli missing' }
python tests/foundation/validate_foundation.py --allow-external-blockers --only-qoder
Write-Host 'Open a new Qoder session, then run /skills reload, /skills, and /mcp reload.'
