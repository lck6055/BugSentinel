import re

RULES = [
    {
        "name": "SQL Injection",
        "pattern": re.compile(r'SELECT.*\+.*', re.IGNORECASE),
        "severity": "HIGH",
    },
    {
        "name": "Hardcoded Credential",
        "pattern": re.compile(r'password\s*=\s*["\'].*["\']', re.IGNORECASE),
        "severity": "HIGH",
    },
    {
        "name": "XSS",
        "pattern": re.compile(r'<script>.*</script>', re.IGNORECASE),
        "severity": "MEDIUM",
    },
]