# Simulated records. Each has an IP address, event, and value.
logs = ['192.168.1.5 LOGIN FAILED'] * 5 + [
    '10.0.0.2 LOGIN SUCCESS',
    '192.168.1.7 PORT_SCAN detected',
    '192.168.1.5 LOGIN FAILED',
    '10.0.0.3 LOGIN SUCCESS',
    '192.168.1.100 LARGE_TRANSFER 50000000'
]
failed = {}
alerts = []
for log in logs:
    ip, event, value = log.split()
    if event == 'LOGIN' and value == 'FAILED':
        failed[ip] = failed.get(ip, 0) + 1
        if failed[ip] == 4:  # Alert once, on the fourth failure for this IP.
            alerts.append(f'[HIGH] BRUTE FORCE: {ip} - 4 failed logins')
    elif event == 'PORT_SCAN':
        alerts.append(f'[MEDIUM] PORT SCAN: {ip}')
    elif event == 'LARGE_TRANSFER' and int(value) > 10_000_000:
        megabytes = int(value) / 1_000_000
        alerts.append(f'[HIGH] POSSIBLE DATA EXFIL: {ip} - {megabytes:.1f} MB')

print('SECURITY ALERTS:')
for alert in alerts:
    print(alert)
print('Total alerts:', len(alerts))
