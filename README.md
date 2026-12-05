# Name-Validator

## Description

Takes a name, cleans up unnecessary spaces, and returns whether or not the name is valid. Validity is determined by character length. Names that are blank or exceed 24 characters are invalid.

## Running the Service

```bash
pip install -r requirements.txt
python app.py
```

The service runs at `http://127.0.0.1:5003` (the same address as `localhost`).  
**It must be running before any requests are sent.**

## Configuration
The maximum length is set in `config.json`, in the same folder as `app.py`. For example:

```json
{ "maxLength": 20 }
```

## Requesting Data

Send an HTTP POST request to http://127.0.0.1:5003/validate with a JSON body

| Field  | Required | Description |
|--------|----------|-------------|
| `name` | yes | Text to check. Spaces at the start and end are removed first |

**Example Call: check a name**

```python
import requests

response = requests.post("http://127.0.0.1:5003/validate", json={"name": "  Biscuit  "})
```

## Receiving Data

The service replies over the same HTTP request with JSON and a status code

| Status Code | Description | Example |
|-------------|-------------|---------|
| 200 | The name is valid | `{"valid": true, "name": "Biscuit"}` |
| 200 | The name is blank | `{"valid": false, "name": "", "reason": "Blank Name"}` |
| 200 | The name is over the limit | `{"valid": false, "name": "...", "reason": "Too Long"}` |
| 400 | `name` is missing or not text | `{"error": "Name Must be a String"}` |

**Example Call:**

```python
data = response.json()

if response.status_code != 200:
    print(data["error"])
elif data["valid"]:
    print(data["name"])
else:
    print(data["reason"])
```

## Test Program

`test.py` sends requests to the service (`app.py`) and checks the responses.

Start the service in one terminal and run the program in a second terminal:

```bash
python test.py
```