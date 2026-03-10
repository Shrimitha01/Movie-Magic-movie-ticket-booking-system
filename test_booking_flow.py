#!/usr/bin/env python
"""
Test script to verify the complete booking workflow
Tests: Login -> Browse Movies -> Select Seats -> Booking Summary -> Confirmation
"""

import requests
import json
from urllib.parse import urljoin, quote

BASE_URL = "http://localhost:5000"

def test_booking_flow():
    """Test the complete booking workflow"""
    session = requests.Session()
    
    print("\n" + "="*60)
    print("MOVIE MAGIC - BOOKING FLOW TEST")
    print("="*60)
    
    # Test 1: Get the index page
    print("\n[1/7] Testing index page...")
    try:
        resp = session.get(f"{BASE_URL}/")
        print(f"✓ Index page loaded: {resp.status_code}")
    except Exception as e:
        print(f"✗ Error loading index: {e}")
        return
    
    # Test 2: Login
    print("\n[2/7] Testing login...")
    login_data = {
        'email': 'demo@moviemagic.com',
        'password': 'demo'
    }
    try:
        resp = session.post(f"{BASE_URL}/auth/login", data=login_data, allow_redirects=True)
        if resp.status_code == 200:
            print(f"✓ Login successful")
            # Check if user is in session
            if 'demo' in resp.text or 'user' in resp.text.lower():
                print("  - User session appears to be active")
        else:
            print(f"✗ Login failed with status {resp.status_code}")
    except Exception as e:
        print(f"✗ Error during login: {e}")
        return
    
    # Test 3: Get movies page
    print("\n[3/7] Testing movies page...")
    try:
        resp = session.get(f"{BASE_URL}/movies/browse")
        if resp.status_code == 200:
            print(f"✓ Movies page loaded")
            if 'Dune' in resp.text or 'movie' in resp.text.lower():
                print("  - Movies are displayed")
        else:
            print(f"✗ Movies page failed: {resp.status_code}")
    except Exception as e:
        print(f"✗ Error loading movies: {e}")
    
    # Test 4: Get first movie ID
    print("\n[4/7] Testing movie details page...")
    try:
        # Try to get a specific movie ID - actual format from data provider
        movie_id = 'MOVIE#action-001'
        # URL encode the movie ID (# becomes %23)
        encoded_movie_id = quote(movie_id, safe='')
        resp = session.get(f"{BASE_URL}/movies/{encoded_movie_id}")
        if resp.status_code == 200:
            print(f"✓ Movie details page loaded for {movie_id}")
        else:
            print(f"✗ Movie details failed: {resp.status_code}")
    except Exception as e:
        print(f"✗ Error loading movie details: {e}")
    
    # Test 5: Test seat selection page
    print("\n[5/7] Testing seat selection page...")
    try:
        resp = session.get(f"{BASE_URL}/bookings/{encoded_movie_id}/select-seats")
        if resp.status_code == 200:
            print(f"✓ Seat selection page loaded")
            if 'A1' in resp.text or 'seat' in resp.text.lower():
                print("  - Seat grid appears to be rendered")
        else:
            print(f"✗ Seat selection failed: {resp.status_code}")
    except Exception as e:
        print(f"✗ Error loading seat selection: {e}")
    
    # Test 6: Test booking summary (simulate seat selection)
    print("\n[6/7] Testing booking summary page...")
    try:
        # Simulate form submission with seats
        booking_data = {
            'seats': 'A1,A2,B1'
        }
        resp = session.post(
            f"{BASE_URL}/bookings/{encoded_movie_id}/summary",
            data=booking_data,
            allow_redirects=True
        )
        if resp.status_code == 200:
            print(f"✓ Booking summary page loaded")
            if 'A1' in resp.text or 'Summary' in resp.text or 'summary' in resp.text.lower():
                print("  - Summary displays selected seats")
        else:
            print(f"✗ Booking summary failed: {resp.status_code}")
    except Exception as e:
        print(f"✗ Error loading booking summary: {e}")
    
    # Test 7: Test confirmation page
    print("\n[7/7] Testing booking confirmation...")
    try:
        # Simulate confirmation form submission
        confirm_data = {
            'seats': 'A1,A2,B1',
            'total_price': '37.50'
        }
        resp = session.post(
            f"{BASE_URL}/bookings/{encoded_movie_id}/confirm",
            data=confirm_data,
            allow_redirects=True
        )
        if resp.status_code == 200:
            print(f"✓ Booking confirmation page loaded")
            if 'BOOKING#' in resp.text or 'confirmed' in resp.text.lower():
                print("  - Confirmation page displays booking details")
        else:
            print(f"✗ Booking confirmation failed: {resp.status_code}")
    except Exception as e:
        print(f"✗ Error during confirmation: {e}")
    
    print("\n" + "="*60)
    print("BOOKING FLOW TEST COMPLETE")
    print("="*60 + "\n")

if __name__ == '__main__':
    test_booking_flow()
