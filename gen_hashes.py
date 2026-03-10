#!/usr/bin/env python
"""Generate password hashes"""
import hashlib

passwords = {
    "demo": "demo",
    "password": "password"
}

for user_label, password in passwords.items():
    hash_val = hashlib.sha256(password.encode()).hexdigest()
    print(f"{user_label:15} -> {hash_val}")
