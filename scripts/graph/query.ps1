param([Parameter(Mandatory=$true)][string]$Question)
if (-not (Test-Path graphify-out/graph.json)) { throw 'graph missing; run graph build' }
graphify query $Question --budget 1800 --graph graphify-out/graph.json
