import requests

URL = "http://127.0.0.1:5003/validate"

for name in [" Bob ", "  ", "a" * 25]:
    response = requests.post(URL, json={"name": name})
    print(response.status_code, response.json())