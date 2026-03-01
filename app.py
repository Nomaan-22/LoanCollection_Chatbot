# app.py (Definitive Final Version)
import os
import pandas as pd
from flask import Flask, request, render_template, jsonify, session
from dotenv import load_dotenv
import google.generativeai as genai

# Load and configure everything
load_dotenv()
app = Flask(__name__)
app.secret_key = os.urandom(24) 

try:
    api_key = os.getenv("GOOGLE_API_KEY")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    print("✅ Google AI Model configured successfully.")
except Exception as e:
    print(f"🔴 ERROR configuring Google AI Model: {e}")
    model = None

customer_data = pd.read_csv('final_persona_data.csv', index_col='CustomerID')
system_prompts = {
    "Struggling but Cooperative": "You are an empathetic and helpful assistant from TVS Credit...",
    "Silent Defaulter": "You are a professional and direct assistant...",
    "Strategic Defaulter": "You are a formal and assertive assistant...",
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start_chat', methods=['POST'])
def start_chat():
    customer_id = request.json.get('customer_id')
    if customer_id in customer_data.index:
        customer_info = customer_data.loc[customer_id]
        persona = customer_info['Persona']
        loan_amount = customer_info['LoanAmount']
        delays_days = customer_info['DelaysDays']
        
        session['persona'] = persona
        session['history'] = [] 
        
        # --- THIS IS THE COMPLETE DICTIONARY ---
        message_templates = {
            "Struggling but Cooperative": {"text": f"Hi there. We see your payment of ₹{loan_amount:,.2f} is overdue. We understand things can be difficult and we're here to help.", "options": ["View payment plans", "Make a partial payment", "Speak to an agent"], "tone": "empathetic"},
            "Strategic Defaulter": {"text": f"Official communication for account {customer_id}. Your balance of ₹{loan_amount:,.2f} is {delays_days} days overdue. Immediate action is required.", "options": ["Pay outstanding amount", "Connect to senior agent"], "tone": "assertive"},
            "Silent Defaulter": {"text": f"Hello. Our records show your loan payment of ₹{loan_amount:,.2f} is overdue. Please take action to resolve this.", "options": ["Make a full payment", "View other options"], "tone": "direct"},
            "Low Risk": {"text": "Hello. This is a standard notification from TVS Credit. All your accounts are in good standing.", "options": [], "tone": "standard"}
        }
        
        default_message = {"text": "Hello. Please contact support for assistance.", "options": [], "tone": "direct"}
        response_data = message_templates.get(persona, default_message)
        
        session['history'].append({'role': 'assistant', 'text': response_data['text']})
        return jsonify(response_data)
    else:
        return jsonify({"text": "CustomerID not found.", "options": [], "tone": "direct"})

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    persona = session.get('persona', 'Low Risk')
    history = session.get('history', [])
    history.append({'role': 'user', 'text': user_message})
    
    system_prompt = system_prompts.get(persona, "You are a helpful assistant.")
    conversation_so_far = "\n".join([f"{msg['role']}: {msg['text']}" for msg in history])
    final_prompt = f"{system_prompt}\n\n--- Conversation History ---\n{conversation_so_far}\n\nAssistant:"
    
    response_text = "Sorry, the AI model is currently unavailable."
    if model:
        try:
            response = model.generate_content(final_prompt)
            response_text = response.text
        except Exception as e:
            print(f"🔴 ERROR during API call: {e}")
            response_text = "I'm having a bit of trouble right now."

    history.append({'role': 'assistant', 'text': response_text})
    session['history'] = history
    
    tone_map = {"Struggling but Cooperative": "empathetic", "Strategic Defaulter": "assertive", "Silent Defaulter": "direct", "Low Risk": "standard"}
    response_tone = tone_map.get(persona, "direct")
    
    return jsonify({"text": response_text, "options": [], "tone": response_tone})

if __name__ == '__main__':
    app.run()