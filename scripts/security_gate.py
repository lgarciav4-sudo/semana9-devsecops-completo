"""Evalua reportes reales, distingue problemas tecnicos de hallazgos."""
import argparse
import json
from pathlib import Path

SEVERITY={'UNKNOWN':0,'INFO':0,'INFORMATIONAL':0,'LOW':1,'MEDIUM':2,'WARNING':2,'HIGH':3,'ERROR':3,'CRITICAL':4}

def read_json(path):
    p=Path(path)
    if not p.is_file():
        raise ValueError(f'Reporte requerido ausente: {path}')
    try:
        return json.loads(p.read_text(encoding='utf-8-sig'))
    except (OSError,ValueError) as exc:
        raise ValueError(f'Reporte invalido: {path}: {exc}') from exc

def trivy_results(report):
    """Admite un informe Trivy válido sin Results cuando no hubo resultados."""
    if not isinstance(report, dict):
        raise ValueError('Trivy: el reporte debe ser un objeto JSON')
    if 'Results' not in report:
        # Trivy puede omitir Results cuando no encuentra paquetes vulnerables.
        # Requerir metadatos evita tratar un JSON vacío/incorrecto como limpio.
        if not all(k in report for k in ('SchemaVersion', 'Trivy', 'ArtifactName', 'ArtifactType')):
            raise ValueError('Trivy: falta Results[] y metadatos de reporte')
        return []
    if not isinstance(report['Results'], list):
        raise ValueError('Trivy: Results debe ser una lista')
    return report['Results']


def analyze(semgrep,trivy_fs,trivy_image,zap):
    findings=[]
    if not isinstance(semgrep.get('results'),list):
        raise ValueError('Semgrep: falta results[]')
    fs_results = trivy_results(trivy_fs)
    image_results = trivy_results(trivy_image)
    if not isinstance(zap.get('site'),list):
        raise ValueError('ZAP: falta site[]')
    for issue in semgrep['results']:
        if not isinstance(issue,dict): continue
        sev=issue.get('extra',{}).get('severity','UNKNOWN').upper()
        findings.append(('SAST',sev,issue.get('check_id','Sin identificador')))
    for kind, results in [('SCA',fs_results),('CONTENEDOR',image_results)]:
        for target in results:
            for issue in target.get('Vulnerabilities') or []:
                findings.append((kind,str(issue.get('Severity','UNKNOWN')).upper(),issue.get('VulnerabilityID','Sin CVE')))
    for site in zap['site']:
        for issue in site.get('alerts',[]):
            risk=str(issue.get('riskcode','0'))
            level={'0':'INFO','1':'LOW','2':'MEDIUM','3':'HIGH'}.get(risk,'UNKNOWN')
            findings.append(('DAST',level,issue.get('alert','Sin identificador')))
    return findings

def main():
    ap=argparse.ArgumentParser()
    for arg in ('semgrep','trivy-fs','trivy-image','zap'):
        ap.add_argument('--'+arg,required=True)
    ap.add_argument('--fail-on',choices=['LOW','MEDIUM','HIGH','CRITICAL'],default='HIGH')
    args=ap.parse_args()
    try:
        findings=analyze(read_json(args.semgrep),read_json(args.trivy_fs),read_json(args.trivy_image),read_json(args.zap))
    except ValueError as exc:
        print('ERROR TECNICO:',exc)
        return 2
    threshold=SEVERITY[args.fail_on]
    blockers=[f for f in findings if SEVERITY.get(f[1],0)>=threshold]
    print(f'Total alertas detectadas: {len(findings)}; umbral: {args.fail_on}; bloqueantes: {len(blockers)}')
    for tool,level,detail in blockers[:30]:
        print(f'[{tool}][{level}] {detail}')
    if blockers:
        print('BUILD BLOQUEADO: se supero el umbral de severidad.')
        return 1
    print('BUILD APROBADO: no se identificaron hallazgos al nivel configurado (no garantiza ausencia de vulnerabilidades).')
    return 0
if __name__=='__main__':
    raise SystemExit(main())
