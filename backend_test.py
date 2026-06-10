import requests
import json
from datetime import datetime

# Backend URL from environment
BACKEND_URL = "https://flutter-greeting.preview.emergentagent.com/api"

def test_root_endpoint():
    """Test the root endpoint GET /api/"""
    print("\n" + "="*60)
    print("TEST 1: Root Endpoint (GET /api/)")
    print("="*60)
    
    try:
        response = requests.get(f"{BACKEND_URL}/", timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("message") == "Hello World":
                print("✅ PASS: Root endpoint returned correct message")
                return True
            else:
                print(f"❌ FAIL: Expected message 'Hello World', got {data.get('message')}")
                return False
        else:
            print(f"❌ FAIL: Expected status 200, got {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ FAIL: Exception occurred - {str(e)}")
        return False

def test_create_status_check():
    """Test creating a status check POST /api/status"""
    print("\n" + "="*60)
    print("TEST 2: Create Status Check (POST /api/status)")
    print("="*60)
    
    try:
        payload = {
            "client_name": "TestClient_" + datetime.now().strftime("%Y%m%d_%H%M%S")
        }
        print(f"Payload: {json.dumps(payload, indent=2)}")
        
        response = requests.post(
            f"{BACKEND_URL}/status",
            json=payload,
            timeout=10
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            data = response.json()
            if "id" in data and "client_name" in data and "timestamp" in data:
                if data["client_name"] == payload["client_name"]:
                    print("✅ PASS: Status check created successfully")
                    return True, data["id"]
                else:
                    print(f"❌ FAIL: Client name mismatch")
                    return False, None
            else:
                print(f"❌ FAIL: Response missing required fields")
                return False, None
        else:
            print(f"❌ FAIL: Expected status 200, got {response.status_code}")
            return False, None
    except Exception as e:
        print(f"❌ FAIL: Exception occurred - {str(e)}")
        return False, None

def test_get_status_checks():
    """Test retrieving status checks GET /api/status"""
    print("\n" + "="*60)
    print("TEST 3: Get Status Checks (GET /api/status)")
    print("="*60)
    
    try:
        response = requests.get(f"{BACKEND_URL}/status", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Number of status checks: {len(data)}")
            if len(data) > 0:
                print(f"Sample record: {json.dumps(data[0], indent=2)}")
            
            # Verify structure of returned data
            if isinstance(data, list):
                if len(data) > 0:
                    first_item = data[0]
                    if "id" in first_item and "client_name" in first_item and "timestamp" in first_item:
                        print("✅ PASS: Status checks retrieved successfully")
                        return True
                    else:
                        print(f"❌ FAIL: Response items missing required fields")
                        return False
                else:
                    print("✅ PASS: Status checks retrieved successfully (empty list)")
                    return True
            else:
                print(f"❌ FAIL: Expected list response, got {type(data)}")
                return False
        else:
            print(f"❌ FAIL: Expected status 200, got {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ FAIL: Exception occurred - {str(e)}")
        return False

def run_all_tests():
    """Run all backend tests"""
    print("\n" + "="*60)
    print("BACKEND API TESTING")
    print(f"Backend URL: {BACKEND_URL}")
    print("="*60)
    
    results = {
        "total": 0,
        "passed": 0,
        "failed": 0
    }
    
    # Test 1: Root endpoint
    results["total"] += 1
    if test_root_endpoint():
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Test 2: Create status check
    results["total"] += 1
    success, status_id = test_create_status_check()
    if success:
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Test 3: Get status checks
    results["total"] += 1
    if test_get_status_checks():
        results["passed"] += 1
    else:
        results["failed"] += 1
    
    # Print summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Total Tests: {results['total']}")
    print(f"Passed: {results['passed']} ✅")
    print(f"Failed: {results['failed']} ❌")
    print(f"Success Rate: {(results['passed']/results['total']*100):.1f}%")
    print("="*60)
    
    return results

if __name__ == "__main__":
    run_all_tests()
