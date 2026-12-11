import re

PATTERNS = [
    ("critical", re.compile(r"\beval\s*\("), "Use of eval() can execute untrusted input."),
    ("critical", re.compile(r"\bexec\s*\("), "Use of exec() can execute dynamically supplied code."),
    ("warning", re.compile(r"(?i)(api[_-]?key|secret|password)\s*=\s*['\"][^'\"]+['\"]"), "Possible hard-coded secret. Load secrets from environment variables."),
    ("warning", re.compile(r"(?i)\bSELECT\b.+\+.+\bFROM\b"), "Possible SQL query built by string concatenation. Use parameterized queries."),
    ("warning", re.compile(r"(?i)verify\s*=\s*False"), "TLS certificate verification appears disabled."),
    ("info", re.compile(r"(?i)https?://"), "URL found. Confirm that network requests use trusted destinations.")
]

def scan_security(code):
    findings = []
    for line_no, line in enumerate(code.splitlines(), 1):
        for severity, pattern, message in PATTERNS:
            if pattern.search(line):
                findings.append({"severity": severity, "line": line_no, "message": message})
    return findings
