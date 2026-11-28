# Evidencias REALES para entregar y video (máximo 7 minutos)

**Antes de grabar:** muestra el enunciado de la plataforma educativa.

| Captura | Qué debe verse | Cómo obtenerla |
|---|---|---|
| 1 | Enunciado exacto de la tarea | Plataforma del curso |
| 2 | App ejecutándose | http://localhost:8000 y http://localhost:8000/docs |
| 3 | Test unitarios | `./scripts/local.ps1 test` |
| 4 | SAST | Terminal y reporte `reports/semgrep.json` |
| 5 | SCA dependencias e imagen | `reports/trivy-fs.json` y `reports/trivy-image.json` |
| 6 | DAST | Resumen real de `reports/zap.html` |
| 7 | Gate | Terminal con resultado de `./scripts/local.ps1 gate` |
| 8 | CI/CD | GitHub Actions, nombres de jobs y Artifacts |

## Guion orientativo (6:30 a 7 minutos)

1. (0:00–0:35) Enunciado y objetivo: unir seguridad al flujo de desarrollo.
2. (0:35–1:15) Aplicación FastAPI, Docker y GitHub Actions.
3. (1:15–2:05) SAST: Semgrep revisa código sin ejecutarlo; explicar **hallazgos reales**.
4. (2:05–2:55) SCA: Trivy busca CVE en dependencias y en la imagen.
5. (2:55–3:45) DAST: ZAP examina la aplicación viva y sus respuestas HTTP.
6. (3:45–4:45) Security Gate: HIGH/CRITICAL bloquea; falta de reporte produce fallo técnico.
7. (4:45–5:50) Mostrar CI en GitHub Actions y artifacts reales.
8. (5:50–6:45) Diferencias, limitaciones y conclusión.

Explica los resultados que **realmente** haya producido tu ejecución. No muestres cifras
inventadas. Que el gate rechace el build puede ser precisamente el resultado correcto.

## Diagrama

```
Git push -> GitHub Actions
                |-- SAST Semgrep ---- report.json --|
                |-- SCA Trivy FS ---- report.json --|--> Security Gate -> permitir/bloquear
                |-- SCA Trivy image - report.json --|
                |-- DAST ZAP -------- zap.json -----|
                `-- SonarCloud (opcional y separado)
```

## Registro de resultados (rellenar tras ejecutar)

- Fecha/hora: __________
- Repositorio y commit: __________
- Ejecución URL: __________
- SAST (cantidad y severidades): __________
- SCA FS (CVE): __________
- Trivy imagen (CVE): __________
- DAST (tipos de alerta): __________
- Gate (código 0/1/2 y motivo): __________
- Artefactos descargados: __________
- Errores técnicos pendientes: __________
