import requests

url = "http://127.0.0.1:8000/v1/chat/completions"

for i in range(4):
    try:
        response = requests.post(
            url,
            json={
                "prompt": "Define Docker in one sentence.",
                "model": "auto"
            },
            timeout=45
        )

        if response.status_code == 200:
            data = response.json()
            print(f"Request {i+1}: {data['model']}")
            print(f"Latency: {data['latency']} s")
        else:
            print(f"Request {i+1}: HTTP {response.status_code}")

    except requests.exceptions.Timeout:
        print(f"Request {i+1}: Timeout")

    except requests.exceptions.RequestException as e:
        print(f"Request {i+1}: Connection error")