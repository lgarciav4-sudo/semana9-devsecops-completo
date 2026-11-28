# Semana 9 - Laboratorio integrador DevSecOps

Proyecto académico **original de demostración**, inspirado en la arquitectura de
https://github.com/AdhamMarzouk/DevSecOps-Pipeline (no es una copia del repositorio del autor).

## Objetivo

Integrar SAST (Semgrep; SonarCloud opcional), SCA de dependencias y contenedor (Trivy),
DAST (OWASP ZAP Baseline) y una puerta de seguridad automatizada (HIGH/CRITICAL) sobre
una aplicación FastAPI local, con GitHub Actions y reportes reales.

**No es una aplicación de producción. No escanear sitios externos sin permiso.**

## Requisitos Windows

- Docker Desktop funcionando en modo Linux
- Git, VS Code, PowerShell
- Python 3.10 o superior (para tests y gate)
- GitHub CLI (`gh`) autenticado para publicar en tu propio repositorio

## Ejecución rápida — PowerShell

```powershell
cd RUTA\SEMANA9_DevSecOps_Lab
docker info
docker compose up -d --build
Start-Process http://localhost:8000
Start-Process http://localhost:8000/docs
Invoke-RestMethod http://localhost:8000/health
```

## Ejecutar pruebas y escaneos

```powershell
.\scripts\local.ps1 test
.\scripts\local.ps1 sast
.\scripts\local.ps1 sca
.\scripts\local.ps1 dast
.\scripts\local.ps1 gate
```

También puedes ejecutar `start` y `stop`. Asegúrate de abrir PowerShell como terminal.

Los reportes quedan en `reports/`: `semgrep.json`, `trivy-fs.json`,
`trivy-image.json`, `zap.json` y `zap.html`.

### Interpretación de la puerta

- Salida 0: no hay hallazgos >= HIGH en **estos reportes** (no significa ausencia de vulnerabilidades)
- Salida 1: **BUILD BLOQUEADO**, hallazgos al nivel umbral
- Salida 2: error técnico, por ejemplo reporte faltante o inválido

No bajes el umbral para obtener verde. Si la puerta bloquea, es evidencia de la política.

## GitHub Actions

Crea un repositorio nuevo en tu cuenta (por ejemplo `semana9-devsecops-completo`),
no sobrescribas el anterior de la Semana 6/7:

```powershell
git init
git add .
git commit -m "Laboratorio DevSecOps completo Semana 9"
git branch -M main
gh repo create semana9-devsecops-completo --public --source=. --remote=origin --push
```

En GitHub > Actions > `Semana 9 - DevSecOps completo`, el primer push ejecuta:
SAST, SCA, DAST en jobs separados y Security Gate que descarga sus reportes.

Para guardar evidencias:
```powershell
gh run list --workflow devsecops-semana9.yml
$runId = gh run list --workflow devsecops-semana9.yml --limit 1 --json databaseId --jq '.[0].databaseId'
gh run view $runId
gh run download $runId --dir .\evidencias-github
```

**El workflow es una plantilla verificable; sus resultados no están confirmados hasta ejecutarlo.**
Si alguna herramienta falla por red/permisos, conserva su log y corrige ese paso sin fabricar reportes.

## SonarCloud — integración adicional

Semgrep ya cubre SAST sin registrarse. Si tu docente requiere **SonarCloud**, configura
un proyecto en https://sonarcloud.io/ con tu repositorio y agrega:
- GitHub Actions secret `SONAR_TOKEN`
- GitHub Actions variables `SONAR_ORGANIZATION` y `SONAR_PROJECT_KEY`

El job de SonarCloud se habilita al establecer ambas variables. El quality gate depende de
la política del proyecto de SonarCloud. No confundir un job saltado con una ejecución exitosa.

## Referencia y límites

El repositorio académico de Adham Marzouk usa FastAPI vulnerable y SAST SonarCloud,
SCA/imagen Trivy y DAST ZAP Full Scan. Este laboratorio es **más conservador**:
usa una aplicación propia de ejemplo y ZAP Baseline (revisión pasiva), segura para ejecución local.
Para afirmar cobertura de pruebas activas tendrías que ejecutarlas explícitamente en tu entorno autorizado.

Ver `docs/EVIDENCIAS_Y_VIDEO.md` para capturas, matriz de evidencias y guion.
