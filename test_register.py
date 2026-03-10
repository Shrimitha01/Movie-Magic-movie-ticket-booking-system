#!/usr/bin/env python
"""Test script to verify user registration"""
from app.user_provider import create_user, get_user_by_email

print("\n✓ Testing User Registration:\n")

# Test registration
result = create_user(
    email="testuser@example.com",
    username="testuser",
    password="testpass123",
    full_name="Test User"
)

print(f"Registration result: {result}")

if result['success']:
    user = get_user_by_email("testuser@example.com")
    if user:
        print(f"✅ Registration Successful!")
        print(f"   Email: {user['Email']}")
        print(f"   Username: {user['Username']}")
        print(f"   Full Name: {user['FullName']}\n")
    else:
        print("❌ User created but not found\n")
else:
    print(f"❌ Registration Failed: {result.get('message')}\n")
