#!/usr/bin/env python3
"""
Test script to verify URL filtering functionality
"""

import requests
import sys

def test_url_filtering():
    """Test that empty query parameters are not added to URLs"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing URL filtering functionality...")
    
    # Test 1: Search with only query parameter
    print("\n1. Testing search with only query parameter...")
    response = requests.get(f"{base_url}/search", params={"query": "test"})
    if response.status_code == 200:
        print("✅ Search with query parameter successful")
        # Check that the URL doesn't contain empty parameters
        if "category=" not in response.url and "priority=" not in response.url:
            print("✅ URL correctly filtered - no empty parameters")
        else:
            print("❌ URL contains empty parameters")
    else:
        print(f"❌ Search failed: {response.status_code}")
    
    # Test 2: Search with query and category
    print("\n2. Testing search with query and category...")
    response = requests.get(f"{base_url}/search", params={
        "query": "bug",
        "category": "Bug"
    })
    if response.status_code == 200:
        print("✅ Search with query and category successful")
        # Check that only the provided parameters are in the URL
        if "query=bug" in response.url and "category=Bug" in response.url:
            print("✅ URL contains only provided parameters")
        else:
            print("❌ URL missing provided parameters")
    else:
        print(f"❌ Search failed: {response.status_code}")
    
    # Test 3: Search with empty parameters (should be filtered out)
    print("\n3. Testing search with empty parameters...")
    response = requests.get(f"{base_url}/search", params={
        "query": "",
        "category": "",
        "priority": "",
        "status": "",
        "tags": ""
    })
    if response.status_code == 200:
        print("✅ Search with empty parameters successful")
        # Check that the URL doesn't contain empty parameters
        if "query=" not in response.url and "category=" not in response.url:
            print("✅ URL correctly filtered - empty parameters removed")
        else:
            print("❌ URL still contains empty parameters")
    else:
        print(f"❌ Search failed: {response.status_code}")
    
    # Test 4: Search with mixed empty and non-empty parameters
    print("\n4. Testing search with mixed parameters...")
    response = requests.get(f"{base_url}/search", params={
        "query": "performance",
        "category": "Performance",
        "priority": "",
        "status": "",
        "tags": ""
    })
    if response.status_code == 200:
        print("✅ Search with mixed parameters successful")
        # Check that only non-empty parameters are in the URL
        if "query=performance" in response.url and "category=Performance" in response.url:
            if "priority=" not in response.url and "status=" not in response.url and "tags=" not in response.url:
                print("✅ URL correctly filtered - only non-empty parameters included")
            else:
                print("❌ URL contains empty parameters")
        else:
            print("❌ URL missing non-empty parameters")
    else:
        print(f"❌ Search failed: {response.status_code}")
    
    # Test 5: Search with no parameters (should go to base search page)
    print("\n5. Testing search with no parameters...")
    response = requests.get(f"{base_url}/search")
    if response.status_code == 200:
        print("✅ Search with no parameters successful")
        # Check that the URL is clean
        if "?" not in response.url:
            print("✅ URL is clean - no query string")
        else:
            print("❌ URL contains unexpected query string")
    else:
        print(f"❌ Search failed: {response.status_code}")
    
    print("\n🎯 URL filtering test completed!")

if __name__ == "__main__":
    try:
        test_url_filtering()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure the server is running on http://localhost:8000")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        sys.exit(1)
