from flask import Flask, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

BASE_URL = "https://galsenapi.pythonanywhere.com/api"

@app.route('/regions', methods=['GET'])
def get_regions():
    response = requests.get(f"{BASE_URL}/regions/")
    return jsonify(response.json())

@app.route('/departements', methods=['GET'])
def get_departments():
    response = requests.get(f"{BASE_URL}/departements/")
    return jsonify(response.json())

@app.route('/arrondissements', methods=['GET'])
def get_arrondissements():
    response = requests.get(f"{BASE_URL}/arrondissements/")
    return jsonify(response.json())

@app.route('/communes', methods=['GET'])
def get_communes():
    response = requests.get(f"{BASE_URL}/communes/")
    return jsonify(response.json())

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))  # Get Heroku port
    app.run(host="0.0.0.0", port=port, debug=True)  # Bind to all network interfaces

