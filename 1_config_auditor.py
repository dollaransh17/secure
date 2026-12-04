from pathlib import Path

config = Path(__file__).with_name('app_config.ini')
if not config.exists():
    config.write_text('''[database]
host = localhost
password = admin123
[server]
debug = True
ssl_enabled = False
''', encoding='utf-8')
    config.chmod(0o644)

# The last octal digit controls access for other users: 4 = read, 2 = write.
issues = []
mode = config.stat().st_mode
if mode & 0o004:
    issues.append(('HIGH', 'World-readable file', 'Use chmod 600'))
if mode & 0o002:
    issues.append(('CRITICAL', 'World-writable file', 'Use chmod 600'))

for line in config.read_text(encoding='utf-8').splitlines():
    if line.lstrip().startswith(('#', ';')) or '=' not in line:
        continue
    key, value = line.lower().split('=', 1)
    key, value = key.strip(), value.strip()
    if key == 'password' and value:
        issues.append(('CRITICAL', 'Plaintext password', 'Use environment variables'))
    if key == 'debug' and value == 'true':
        issues.append(('MEDIUM', 'Debug enabled', 'Disable debug mode'))
    if key == 'ssl_enabled' and value == 'false':
        issues.append(('HIGH', 'SSL disabled', 'Enable TLS'))

priority = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
issues.sort(key=lambda x: priority[x[0]])
print('Configuration Auditor')
for severity, issue, fix in issues:
    print(f'[{severity}] {issue} | Fix: {fix}')
print('Total issues:', len(issues))
