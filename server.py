from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "AI API is LIVE!"

@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if request.method == 'GET':
        return "Use POST with JSON message"

    data = request.json or {}
    msg = data.get("message", "")

    return jsonify({
        "reply": f"You said: {msg}"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)