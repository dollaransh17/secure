# Simulated database and project dependencies from the lab manual.
database = {
    'requests': ('2.18.0', '2.19.1', 'CVE-2018-18074', 'HIGH', 'Credential leak'),
    'pyyaml': ('3.0.0', '5.3.0', 'CVE-2020-1747', 'CRITICAL', 'Code execution'),
    'cryptography': ('2.0.0', '2.6.1', 'CVE-2018-10903', 'MEDIUM', 'Finalize vulnerability'),
    'pillow': ('5.0.0', '6.2.0', 'CVE-2019-16865', 'HIGH', 'Denial of service')
}
dependencies = {
    'requests': '2.18.4', 'pyyaml': '3.13', 'numpy': '1.19.0',
    'pillow': '7.0.0', 'cryptography': '2.3.1', 'boto3': '1.17.0'
}

def version(number):
    # Compare numbers, padding a short lab version like 3.1 to [3, 1, 0].
    parts = [int(part) for part in number.split('.')]
    return parts + [0] * (3 - len(parts))

vulnerable = []
unmatched = []
for name, installed in dependencies.items():
    if name in database:
        low, high, cve, severity, detail = database[name]
        if version(low) <= version(installed) <= version(high):
            vulnerable.append((severity, name, installed, cve, detail))
            continue
    unmatched.append((name, installed))

priority = {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
vulnerable.sort(key=lambda x: priority[x[0]])
print('VULNERABLE PACKAGES (simulated database):')
for severity, name, installed, cve, detail in vulnerable:
    print(f'[{severity}] {name}=={installed}: {cve} - {detail}')
print('\nNO MATCH IN SAMPLE DATABASE:')
for name, installed in unmatched:
    print(f'{name}=={installed}')
print(f'\nSummary: {len(vulnerable)} vulnerable, {len(unmatched)} unmatched')
