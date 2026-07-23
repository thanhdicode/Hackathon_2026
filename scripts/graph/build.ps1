if (-not (Get-Command graphify -ErrorAction SilentlyContinue)) { throw 'graphify missing' }
graphify extract . --force
if (-not (Test-Path graphify-out/graph.json)) { throw 'graph.json missing' }
$head = git rev-parse HEAD
@{ state='READY'; git_head=$head; verified_artifacts=@('graph.json','GRAPH_REPORT.md','graph.html') } | ConvertTo-Json | Set-Content graphify-out/STATUS.json
