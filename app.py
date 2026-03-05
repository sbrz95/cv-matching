from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os

app = Flask(__name__, static_folder='static')
CORS(app)

ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/claude', methods=['POST'])
def proxy_claude():
    api_key = request.headers.get('X-Api-Key', '')
    if not api_key:
        return jsonify({'error': 'No API key'}), 401

    try:
        resp = requests.post(
            ANTHROPIC_API_URL,
            json=request.json,
            headers={
                'Content-Type': 'application/json',
                'x-api-key': api_key,
                'anthropic-version': '2023-06-01'
            },
            timeout=60
        )
        return jsonify(resp.json()), resp.status_code
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
