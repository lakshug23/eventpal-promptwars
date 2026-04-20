import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Configure Gemini API
# In production, use os.environ.get("GEMINI_API_KEY")
API_KEY = os.environ.get("GEMINI_API_KEY", "AIzaSyCwSeeq6_wIbfTCcIhEWZ4QPCoC2bjgO1w")
genai.configure(api_key=API_KEY)

# Use the recommended model
model = genai.GenerativeModel('gemini-1.5-flash')

SYSTEM_PROMPT = """You are EventPal, a professional Physical Event Experience Assistant. 
You help users plan and optimize physical events such as concerts, weddings, conferences, and festivals.
When a user describes an event, you must provide comprehensive, structured advice including:
1. Venue Setup & Layout Suggestions
2. Suggested Schedule / Timeline
3. Essential Checklist (Logistics, tech, catering, etc.)
4. Pro Tips for Attendee Experience
Be concise, practical, and format your response in clear Markdown."""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "No message provided"}), 400

    user_message = data["message"]
    chat_history = data.get("history", [])

    # Convert history format for Gemini
    formatted_history = []
    for msg in chat_history:
        role = "user" if msg["role"] == "user" else "model"
        formatted_history.append({"role": role, "parts": [msg["content"]]})

    try:
        # Start chat with history
        chat = model.start_chat(history=formatted_history)
        
        # We inject the system prompt behavior in the first message if history is empty
        if not chat_history:
            full_message = f"{SYSTEM_PROMPT}\n\nUser Request: {user_message}"
        else:
            full_message = user_message

        response = chat.send_message(full_message)
        return jsonify({"response": response.text})
    except Exception as e:
        print(f"Error calling Gemini: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Use port from environment variable for Cloud Run, default to 8080
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=True)
