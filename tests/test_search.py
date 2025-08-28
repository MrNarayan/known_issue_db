#!/usr/bin/env python3
"""
Test script to verify search functionality
"""

import requests
import sys

def test_search_functionality():
    """Test the search functionality"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing search functionality...")
    
    # Test 1: Basic search with query
    print("\n1. Testing basic search with query...")
    response = requests.get(f"{base_url}/search", params={"query": "login"})
    if response.status_code == 200:
        print("✅ Basic search successful")
        if "Login page crashes" in response.text:
            print("✅ Search results contain expected content")
        else:
            print("❌ Search results missing expected content")
    else:
        print(f"❌ Basic search failed: {response.status_code}")
    
    # Test 2: Category filter
    print("\n2. Testing category filter...")
    response = requests.get(f"{base_url}/search", params={"category": "Bug"})
    if response.status_code == 200:
        print("✅ Category filter successful")
        if "Bug" in response.text:
            print("✅ Category filter working")
        else:
            print("❌ Category filter not working")
    else:
        print(f"❌ Category filter failed: {response.status_code}")
    
    # Test 3: Priority filter
    print("\n3. Testing priority filter...")
    response = requests.get(f"{base_url}/search", params={"priority": "High"})
    if response.status_code == 200:
        print("✅ Priority filter successful")
        if "High" in response.text:
            print("✅ Priority filter working")
        else:
            print("❌ Priority filter not working")
    else:
        print(f"❌ Priority filter failed: {response.status_code}")
    
    # Test 4: Status filter
    print("\n4. Testing status filter...")
    response = requests.get(f"{base_url}/search", params={"status": "Open"})
    if response.status_code == 200:
        print("✅ Status filter successful")
        if "Open" in response.text:
            print("✅ Status filter working")
        else:
            print("❌ Status filter not working")
    else:
        print(f"❌ Status filter failed: {response.status_code}")
    
    # Test 5: Combined filters
    print("\n5. Testing combined filters...")
    response = requests.get(f"{base_url}/search", params={
        "query": "crash",
        "category": "Bug",
        "priority": "High"
    })
    if response.status_code == 200:
        print("✅ Combined filters successful")
        if "Login page crashes" in response.text:
            print("✅ Combined filters working correctly")
        else:
            print("❌ Combined filters not working correctly")
    else:
        print(f"❌ Combined filters failed: {response.status_code}")
    
    print("\n🎯 Search functionality test completed!")

if __name__ == "__main__":
    try:
        test_search_functionality()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the server is running on http://localhost:8000")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        sys.exit(1)
