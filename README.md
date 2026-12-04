# Secure programming lab

Open a terminal in this folder and run any one of the commands below with Python 3. Each script runs on its own using the standard library. All examples work offline.

## 1. Secure Configuration Auditor

**Aim.** Find insecure settings and file permissions in a sample configuration.

The script creates `app_config.ini` with a dummy password, debug mode enabled, TLS disabled, and permissions `0644`. It checks access for other users and reads each setting. For each issue it prints the severity and a suggested fix.

```sh
python3 1_config_auditor.py
```

**Expected output.** On macOS or Linux, the default sample reports a plaintext password, a world-readable file, disabled SSL, and enabled debug mode. The last line is `Total issues: 4`.

## 2. Software Dependency Vulnerability Checker

**Aim.** Identify dependency versions that match a simulated vulnerability record.

The script looks up each of six sample packages in a built-in dictionary. It compares the numeric parts of the version against the record's inclusive lower and upper bounds. Each match includes a severity, CVE identifier, and description. An unmatched package has no matching record in this practice dataset.

```sh
python3 2_dependency_checker.py
```

**Expected output.** PyYAML, requests, and cryptography match. NumPy, Pillow, and boto3 are unmatched. The last line is `Summary: 3 vulnerable, 3 unmatched`.

## 3. Secure Password Manager with Hashing and Strength Checking

**Aim.** Generate a password, check its strength, and verify it using a salted hash.

The script generates a 14-character practice password until it passes five checks. It hashes the password with a fresh random salt using PBKDF2-HMAC-SHA256. To verify a guess, it hashes the guess with the same salt and compares the two hashes. The demo keeps its data in memory.

```sh
python3 3_password_manager.py
```

**Expected output.** The password, salt, and hash vary each run. Length, uppercase, lowercase, digit, and special character each show `PASS`. The results include `Strength: 5/5`, `Correct password: True`, and `Wrong password: False`.

## 4. Log-Based Intrusion Detection System

**Aim.** Identify suspicious activity in simulated network logs.

The script reads a built-in list of events. It counts failed logins by IP address and alerts once on the fourth failure. It also reports a labeled port scan and flags transfers larger than 10,000,000 bytes.

```sh
python3 4_intrusion_detection.py
```

**Expected output.** The alerts identify repeated login failures from `192.168.1.5`, a port scan from `192.168.1.7`, and a 50.0 MB transfer from `192.168.1.100`. The last line is `Total alerts: 3`.

## 5. Static Code Vulnerability Scanner

**Aim.** Flag potentially risky code and report its line number.

The scanner creates `sample_code.txt` and searches each line with regular expressions. It only reads the sample as text. It groups findings by severity so the highest-priority lines appear first.

```sh
python3 5_static_scanner.py
```

**Expected output.** The default sample produces two hardcoded credential findings and one each for code injection, command injection, unsafe deserialization, insecure HTTP, and input validation. The last line is `Total issues: 7`.

To practice, edit `app_config.ini` or `sample_code.txt` and rerun its checker. Each checker keeps your edits and recreates its default sample if the file is missing.
