param([string]$Action = 'start')
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force reports | Out-Null
switch ($Action) {
  'start' { docker compose up -d --build; Write-Host 'App: http://localhost:8000  API: http://localhost:8000/docs' }
  'stop' { docker compose down }
  'test' { python -m pip install -r app/requirements.txt pytest httpx; python -m pytest -q }
  'sast' { docker run --rm -v "${PWD}:/src" -w /src semgrep/semgrep semgrep scan --config p/default --json --output reports/semgrep.json app/ }
  'sca' { docker run --rm -v "${PWD}:/work" aquasec/trivy:latest fs --scanners vuln --format json --output /work/reports/trivy-fs.json /work/app; docker build -t semana9-devsecops:local ./app; docker run --rm -v "${PWD}:/work" -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --scanners vuln --format json --output /work/reports/trivy-image.json semana9-devsecops:local }
  'dast' {
    docker compose up -d --build
    docker run --rm -v "${PWD}:/zap/wrk/:rw" ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://host.docker.internal:8000 -m 1 -J zap.json -r zap.html -I
    if (Test-Path './zap.json') { Move-Item -Force './zap.json' './reports/zap.json' }
    if (Test-Path './zap.html') { Move-Item -Force './zap.html' './reports/zap.html' }
  }
  'gate' { python scripts/security_gate.py --semgrep reports/semgrep.json --trivy-fs reports/trivy-fs.json --trivy-image reports/trivy-image.json --zap reports/zap.json --fail-on HIGH }
  default { Write-Host 'Acciones: start, stop, test, sast, sca, dast, gate' }
}
