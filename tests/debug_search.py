#!/usr/bin/env python3
"""
Debug script to test search functionality
"""

import requests
import sys

def debug_search():
    """Debug search functionality"""
    base_url = "http://localhost:8000"
    
    print("🔍 Debugging search functionality...")
    
    # Test 1: Simple search
    print("\n1. Testing simple search...")
    try:
        response = requests.get(f"{base_url}/search", params={"query": "test"})
        print(f"Status: {response.status_code}")
        print(f"URL: {response.url}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")
    
    # Test 2: Search with category
    print("\n2. Testing search with category...")
    try:
        response = requests.get(f"{base_url}/search", params={"category": "Bug"})
        print(f"Status: {response.status_code}")
        print(f"URL: {response.url}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")
    
    # Test 3: Search with priority
    print("\n3. Testing search with priority...")
    try:
        response = requests.get(f"{base_url}/search", params={"priority": "High"})
        print(f"Status: {response.status_code}")
        print(f"URL: {response.url}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")
    
    # Test 4: Search with status
    print("\n4. Testing search with status...")
    try:
        response = requests.get(f"{base_url}/search", params={"status": "Open"})
        print(f"Status: {response.status_code}")
        print(f"URL: {response.url}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")
    
    # Test 5: Combined search
    print("\n5. Testing combined search...")
    try:
        response = requests.get(f"{base_url}/search", params={
            "query": "bug",
            "category": "Bug",
            "priority": "High"
        })
        print(f"Status: {response.status_code}")
        print(f"URL: {response.url}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    try:
        debug_search()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the server is running on http://localhost:8000")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Debug failed with error: {e}")
        sys.exit(1)
