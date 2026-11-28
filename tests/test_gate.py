from scripts.security_gate import analyze, SEVERITY

def test_severity_ranking():
    assert SEVERITY['CRITICAL'] > SEVERITY['HIGH'] > SEVERITY['MEDIUM']

def test_zero_findings():
    assert analyze({'results':[]},{'Results':[]},{'Results':[]},{'site':[]})==[]

def test_high_vulnerability():
    got=analyze({'results':[]},{'Results':[{'Vulnerabilities':[{'Severity':'HIGH','VulnerabilityID':'TEST-CVE'}]}]},{'Results':[]},{'site':[]})
    assert got==[('SCA','HIGH','TEST-CVE')]

def test_zap_risk_mapping():
    got=analyze({'results':[]},{'Results':[]},{'Results':[]},{'site':[{'alerts':[{'riskcode':'2','alert':'CSP'}]}]})
    assert got==[('DAST','MEDIUM','CSP')]
