import requests
import time
import json

BASE_URL = "http://127.0.0.1:8000"

print("--- Testing FastAPI Backend ---")
print("1. Please ensure you have run: .\\lexa_env\\Scripts\\uvicorn backend.main:app --reload")
print("Waiting 3 seconds just in case it's booting up in another terminal...")
time.sleep(3)

try:
    # 1. Health
    print("\n[GET /health]")
    res = requests.get(f"{BASE_URL}/health")
    print(res.status_code, res.json())
    
    # 2. Analyze Text
    print("\n[POST /api/analyze] - Text Input")
    payload = {
        "input_type": "text",
        "content": "urgent need you to verify credentials immediately phishing"
    }
    res = requests.post(f"{BASE_URL}/api/analyze", json=payload)
    print(res.status_code)
    print(json.dumps(res.json(), indent=2))

    if res.status_code == 200:
        incident_id = res.json()["incident_id"]
        
        # 3. Submit Feedback
        print(f"\n[POST /api/feedback] - For Incident {incident_id}")
        fb = {
            "incident_id": incident_id,
            "rating": 5,
            "comment": "Spot on catching the phishing attempt!"
        }
        res_fb = requests.post(f"{BASE_URL}/api/feedback", json=fb)
        print(res_fb.status_code, res_fb.json())

    # 4. History
    print("\n[GET /api/history]")
    res_hist = requests.get(f"{BASE_URL}/api/history?limit=1")
    print(res_hist.status_code)
    print(json.dumps(res_hist.json(), indent=2))

    # 5. Threats Dropdown
    print("\n[GET /api/threats]")
    res_t = requests.get(f"{BASE_URL}/api/threats")
    print(res_t.status_code)
    # print summary length
    print(f"Loaded {len(res_t.json()['threats'])} threats in catalog.")

except Exception as e:
    print(f"Error connecting to server. Is it running? {e}")
