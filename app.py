from flask import Flask, request, jsonify, render_template
from model import model_response
app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    message = request.json.get('message')
    system_prompt = "You are an AI assistant helping with customer inquiries. Provide a helpful and concise response."
    try:
        ai_response = model_response(system_prompt, message)
        return jsonify(ai_response.dict())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
