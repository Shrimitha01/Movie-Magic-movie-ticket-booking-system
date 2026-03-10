#!/usr/bin/env python
"""Test script to verify user authentication"""
from app.user_provider import verify_password, get_user_by_email

# Test with demo user (password: demo)
print("\n✓ Testing User Authentication:\n")

email = "demo@moviemagic.com"
password = "demo"

if verify_password(email, password):
    user = get_user_by_email(email)
    print(f"✅ Login Successful!")
    print(f"   Email: {user['Email']}")
    print(f"   Username: {user['Username']}")
    print(f"   Full Name: {user['FullName']}\n")
else:
    print("❌ Login Failed\n")

# Test with john user (password: password)
email2 = "user@example.com"
password2 = "password"

if verify_password(email2, password2):
    user2 = get_user_by_email(email2)
    print(f"✅ Login Successful!")
    print(f"   Email: {user2['Email']}")
    print(f"   Username: {user2['Username']}")
    print(f"   Full Name: {user2['FullName']}\n")
else:
    print("❌ Login Failed\n")
