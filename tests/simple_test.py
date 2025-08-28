#!/usr/bin/env python3
"""
Very simple test to isolate the 500 error
"""

import requests

def simple_test():
    """Simple test to isolate the issue"""
    base_url = "http://localhost:8000"
    
    print("🧪 Simple test to isolate the issue...")
    
    # Test 1: Just the search page without parameters
    print("\n1. Testing search page without parameters...")
    try:
        response = requests.get(f"{base_url}/search")
        print(f"Status: {response.status_code}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")
    
    # Test 2: Search with just a query (this works)
    print("\n2. Testing search with query only...")
    try:
        response = requests.get(f"{base_url}/search", params={"query": "test"})
        print(f"Status: {response.status_code}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")
    
    # Test 3: Search with just category (this fails)
    print("\n3. Testing search with category only...")
    try:
        response = requests.get(f"{base_url}/search", params={"category": "Bug"})
        print(f"Status: {response.status_code}")
        if response.status_code != 200:
            print(f"Error: {response.text}")
    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    simple_test()
