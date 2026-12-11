from analyzer.security_checker import scan_security

def test_detects_eval():
    findings = scan_security("result = eval(user_input)")
    assert any(item["severity"] == "critical" for item in findings)

def test_empty_code():
    assert scan_security("") == []
