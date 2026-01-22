from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
from openai import OpenAI

# Load env variables
load_dotenv()

# Create OpenAI client (NEW SDK)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)
CORS(app)

SYSTEM_PROMPT = """
You are an AI Personalized Education Tutor.
Your job is to help students score higher marks.

When a student tells:
- subject
- marks

You must:
1. Identify weak areas
2. Give a step-by-step improvement plan
3. Suggest daily practice
4. Encourage the student
"""

@app.route("/")
def home():
    return "AI Chatbot Backend (New OpenAI SDK) is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    if not user_message:
        return jsonify({"reply": "Please tell me your subject and marks."})

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7
        )

        reply = response.choices[0].message.content
        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": f"AI error: {str(e)}"})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
