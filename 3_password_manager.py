import hashlib
import secrets
import string

special = '!@#$%'
chars = string.ascii_letters + string.digits + special

def strength(password):
    return {
        'Length >= 8': len(password) >= 8,
        'Uppercase': any(c.isupper() for c in password),
        'Lowercase': any(c.islower() for c in password),
        'Digit': any(c.isdigit() for c in password),
        'Special character': any(c in special for c in password),
    }

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 600_000).hex()

def verify(candidate, salt, stored_hash):
    return secrets.compare_digest(hash_password(candidate, salt), stored_hash)

while True:
    password = ''.join(secrets.choice(chars) for _ in range(14))
    checks = strength(password)
    if all(checks.values()):
        break

salt = secrets.token_bytes(16)
stored_hash = hash_password(password, salt)

print('Generated password:', password)
for label, passed in checks.items():
    print(f"{label}: {'PASS' if passed else 'FAIL'}")
print(f'Strength: {sum(checks.values())}/5')
print('Salt:', salt.hex())
print('Hash:', stored_hash)
print('Correct password:', verify(password, salt, stored_hash))
print('Wrong password:', verify('wrongpass', salt, stored_hash))
