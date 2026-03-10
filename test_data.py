#!/usr/bin/env python
"""Test script to verify mock data loads"""
from app.data_provider import get_all_movies, get_all_theaters

movies = get_all_movies()
theaters = get_all_theaters()

print(f"\n✓ Movies loaded: {len(movies)}")
print(f"✓ Theaters loaded: {len(theaters)}\n")

if movies:
    print(f"Sample movies:")
    for i, m in enumerate(movies[:3]):
        print(f"  {i+1}. {m['Title']} ({m['Genre']})")

if theaters:
    print(f"\nSample theaters:")
    for i, t in enumerate(theaters[:3]):
        print(f"  {i+1}. {t['Name']} - {t['City']}")

print("\n✅ Data provider is working!\n")
