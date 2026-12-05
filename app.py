import json
from pathlib import Path
from flask import Flask, jsonify, request
from flask_cors import CORS

CONFIG_FILE = Path(__file__).with_name("config.json")
PORT = 5003

app = Flask(__name__)
CORS(app)

def loadMaxLength():
    with open(CONFIG_FILE, encoding="utf-8") as f:
        return json.load(f)["maxLength"]

def checkName(name, maxLength):
    cleanedName = name.strip()

    if not cleanedName:
        return {"valid": False, "name": cleanedName, "reason": "Blank Name"}

    if len(cleanedName) > maxLength:
        return {"valid": False, "name": cleanedName, "reason": "Too Long"}

    return {"valid": True, "name": cleanedName}

@app.post("/validate")
def validate():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(data.get("name"), str):
        return jsonify(error="Name Must be a String"), 400

    return jsonify(checkName(data["name"], loadMaxLength())), 200

if __name__ == "__main__":
    app.run(port=PORT)