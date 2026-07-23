if (-not (Get-Command graphify -ErrorAction SilentlyContinue)) { throw 'graphify missing' }
graphify extract . --update
if (-not (Test-Path graphify-out/graph.json)) { throw 'graph.json missing' }
