from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
session = requests.Session()  # Reuse the same TCP connection

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    user_input = data.get('query', '')

    payload = {
        "model": "mistral",
        "prompt": f"You are an agriculture expert named Agri Consult Pro. Answer this: {user_input}",
        "stream": False
    }

    try:
        response = session.post(OLLAMA_URL, json=payload, timeout=5)  # Add a timeout for faster error handling
        result = response.json()
        return jsonify({"answer": result.get("response", "Sorry, I couldn't respond.")})
    except Exception as e:
        return jsonify({"answer": f"Error: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True)
