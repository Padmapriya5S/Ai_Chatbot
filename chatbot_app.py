
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Set Gemini API key
API_KEY = "AIzaSyBZWURWgwFHMoqWSFo2SckCX5T2OLw3QQM"  # 🔐 Replace with your API key
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("models/gemini-1.5-flash")

# Save messages in a lightweight text file
def save_chat(user_msg, bot_msg):
    with open("chat_log.txt", "a", encoding="utf-8") as f:
        f.write(f"User: {user_msg}\nBot: {bot_msg}\n\n")

def chatbot_response(user_input):
    try:
        response = model.generate_content(user_input)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

@app.route("/")
def home():
    return render_template("chat.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_input = request.json.get("msg", "")
    reply = chatbot_response(user_input)
    save_chat(user_input, reply)
    return jsonify({"response": reply})

if __name__ == "__main__":
    app.run(debug=True)  