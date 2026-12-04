SECURE - Five Defensive Programming Lab Programs

Requirements: Python 3, no pip installations.
Extract Secure.zip, open the Secure folder in VS Code, and open a terminal.
Run these commands individually (use python instead of python3 on Windows):

python3 1_config_auditor.py
python3 2_dependency_checker.py
python3 3_password_manager.py
python3 4_intrusion_detection.py
python3 5_static_scanner.py

Expected results: 4 configuration issues, 3 vulnerable and 3 unmatched
packages, strength 5/5 and True/False password checks, 3 intrusion alerts,
7 static findings.

Notes: File permissions demonstration is intended for macOS/Linux.
The dependency database and versions are simulated from the lab manual,
not a current vulnerability feed or real installed-environment audit.
The password demo uses a fresh random salt and PBKDF2-HMAC-SHA256.
The IDS uses a pre-labeled port scan and simplified logs; it is not a live IDS.
The static scanner uses heuristic patterns and never runs the sample code.
Programs 1 and 5 create missing sample files and preserve edits on reruns.
See README.md for each experiment's aim, explanation, command, and output.
