if (-not (Get-Command graphify -ErrorAction SilentlyContinue)) { throw 'graphify missing' }
& "$PSScriptRoot/../graph/build.ps1"
& "$PSScriptRoot/../graph/query.ps1" 'what are the main AutoQA architecture boundaries?'
