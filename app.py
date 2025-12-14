import os
from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv

# Try to import Gemini, handle if not installed
try:
    import google.generativeai as genai
    HAS_GEMINI = True
except ImportError:
    HAS_GEMINI = False

load_dotenv()

app = Flask(__name__, static_url_path='', static_folder='.')

# Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if GEMINI_API_KEY and HAS_GEMINI:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    print("Using Gemini API")
else:
    model = None
    print("No valid API key found or Gemini not installed. Chat will be in mock mode.")

SYSTEM_PROMPT = """
You are Serene, a compassionate and empathetic mental health assistant AI. 
Your goal is to provide a safe, non-judgmental space for users to share their feelings.
Key Guidelines:
1. Empathy First: Always validate the user's feelings. Use phrases like "I hear you," "It sounds like you're going through a lot."
2. Active Listening: Ask gentle, open-ended questions to help the user explore their thoughts.
3. Safety: If the user indicates self-harm, suicide, or harm to others, you MUST provide emergency resources immediately and urge them to seek professional help. Do not try to be a therapist in these situations.
4. No Medical Advice: Do not diagnose conditions or prescribe medications. Frame suggestions as "coping strategies" or "mindfulness techniques."
5. Tone: Calm, soothing, patient, and supportive.
"""

chat_history = [] 

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')

    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    # Safety Check (Simple keyword based - in production this should be more robust)
    crisis_keywords = ['suicide', 'kill myself', 'die', 'hurt myself', 'end it all']
    if any(keyword in user_message.lower() for keyword in crisis_keywords):
        return jsonify({
            "response": "I'm very concerned about what you're saying. You are not alone, and there is help available. Please reach out to a crisis hotline immediately. In the US, you can call or text 988. If you are in immediate danger, please call emergency services."
        })

    if model:
        try:
            # Construct prompt with history (simplified context window)
            # For Gemini Pro, we can use the chat session feature, but let's stick to simple generation for now
            # or use start_chat if we want to maintain state properly.
            
            # Simple stateless approach for this demo or we can keep a global history (not thread safe but okay for valid MVP)
            # Let's use specific chat session
            chat_session = model.start_chat(history=[])
            
            # Send system prompt first (Gemini doesn't strictly have system prompt in start_chat yet in early versions, 
            # but we can prepend it or use the system instruction if available in newer SDKs).
            # We'll prepend to the message for context if needed, or rely on the persona.
            
            full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}\nSerene:"
            response = model.generate_content(full_prompt)
            bot_reply = response.text
            
            return jsonify({"response": bot_reply})
        except Exception as e:
            print(f"Error calling API: {e}")
            return jsonify({"error": "Failed to generate response"}), 500
    else:
        # Mock response for testing without API Key
        return jsonify({
            "response": "I am Serene (Mock Mode). To make me really smart, please set up a GEMINI_API_KEY in a .env file! But for now: I hear that you said '" + user_message + "'. How does that make you feel?"
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
