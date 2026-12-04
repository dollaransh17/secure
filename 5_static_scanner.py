import re
from pathlib import Path

# Sample code is text only; it is never executed.
source = Path(__file__).with_name('sample_code.txt')
if not source.exists():
    source.write_text('''import os, pickle
password = "admin123"
SECRET = "mysecretkey"
cmd = input("Enter command: ")
os.system(cmd)
data = eval(user_input)
url = "http://api.example.com/data"
res = pickle.load(open("data.pkl", "rb"))
''', encoding='utf-8')
rules = [
    (r'\beval\s*\(', 'CRITICAL', 'Code injection risk'),
    (r'\bexec\s*\(', 'CRITICAL', 'Code injection risk'),
    (r'os\.system\s*\(', 'HIGH', 'Command injection risk'),
    (r'pickle\.loads?\s*\(', 'HIGH', 'Unsafe deserialization'),
    (r'''\b(password|secret)\s*=\s*["']''', 'HIGH', 'Hardcoded credential'),
    (r'http://', 'MEDIUM', 'Insecure HTTP URL'),
    (r'\binput\s*\(', 'LOW', 'Validate user input')
]
issues = []
for number, line in enumerate(source.read_text(encoding='utf-8').splitlines(), 1):
    for pattern, severity, message in rules:
        if re.search(pattern, line, re.IGNORECASE):
            issues.append((severity, number, message))
priority = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
issues.sort(key=lambda x: priority[x[0]])
for severity, number, message in issues:
    print(f'[{severity}] Line {number}: {message}')
print('Total issues:', len(issues))
