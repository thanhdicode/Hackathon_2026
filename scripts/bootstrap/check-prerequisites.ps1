$commands = @('git','node','npm','python','uv','docker','qodercli','graphify','graphify-mcp')
$missing = $false
foreach ($cmd in $commands) {
  if (Get-Command $cmd -ErrorAction SilentlyContinue) { Write-Host "OK      $cmd" }
  else { Write-Host "MISSING $cmd"; $missing = $true }
}
if ($missing) { exit 1 }
