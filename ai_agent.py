# ============================================
# SOCIAL-TO-LEAD AI AGENT - SINGLE FILE VERSION
# ============================================
# Save as: ai_agent.py
# Run: python ai_agent.py
# Open: http://localhost:5000 in browser
# ============================================

import os
import json
import csv
from datetime import datetime
from typing import Dict, List, Any
import random
import time

# ========== FAKE AI FUNCTIONS (For Demo) ==========
# These simulate the AI without needing API keys
# Remove these and uncomment OpenAI code for real version

class FakeAI:
    """Fake AI that simulates responses without needing API key"""
    
    @staticmethod
    def get_answer(question):
        """Simulate RAG responses"""
        knowledge = {
            "pricing": "CreatorBoost Pro Plans:\n- Basic: $29/month\n- Pro: $79/month (Most Popular)\n- Enterprise: $199/month\n\nFree trial: 14 days",
            "features": "Features:\n1. Schedule posts\n2. Analytics\n3. AI content ideas\n4. Multi-platform support",
            "pro plan": "Pro Plan ($79/month):\n- 3 platforms\n- Advanced analytics\n- AI content suggestions\n- Priority email support",
            "trial": "14-day free trial, no credit card needed!"
        }
        
        question_lower = question.lower()
        
        if "price" in question_lower or "cost" in question_lower or "how much" in question_lower:
            return knowledge["pricing"]
        elif "feature" in question_lower or "what can" in question_lower:
            return knowledge["features"]
        elif "pro" in question_lower:
            return knowledge["pro plan"]
        elif "trial" in question_lower or "try" in question_lower:
            return knowledge["trial"]
        elif "hello" in question_lower or "hi" in question_lower:
            return "Hello! I'm your CreatorBoost AI assistant. How can I help you today?"
        else:
            return f"I can help with pricing, features, and getting started with CreatorBoost Pro. You asked: '{question}'"

    @staticmethod
    def detect_intent(message):
        """Simulate intent detection"""
        high_intent_keywords = ["buy", "purchase", "sign up", "trial", "demo", "start", "pro plan", "want to try"]
        message_lower = message.lower()
        
        for keyword in high_intent_keywords:
            if keyword in message_lower:
                return "HIGH_INTENT"
        return "LOW_INTENT"
    
    @staticmethod
    def extract_info(message, field):
        """Simulate info extraction"""
        if field == "name":
            if "name is" in message.lower():
                return message.split("name is")[-1].strip()
            elif "i'm " in message.lower():
                return message.split("i'm ")[-1].strip().rstrip('.')
            elif "call me" in message.lower():
                return message.split("call me")[-1].strip()
            else:
                return "John Doe"  # Default
        elif field == "email":
            if "@" in message:
                for word in message.split():
                    if "@" in word and "." in word:
                        return word.strip()
            return "test@example.com"  # Default
        elif field == "platform":
            platforms = ["YouTube", "Instagram", "TikTok", "Twitter"]
            message_lower = message.lower()
            for platform in platforms:
                if platform.lower() in message_lower:
                    return platform
            return random.choice(platforms)  # Default
        return "Unknown"

# ========== LEAD CAPTURE ==========
def mock_lead_capture(name, email, platform):
    """Required function - DO NOT CHANGE NAME"""
    print(f"\n[SYSTEM] Lead captured successfully: {name}, {email}, {platform}")
    
    # Save to CSV
    with open("leads.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, email, platform, datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
    
    # Save to JSON for web display
    try:
        with open("leads.json", "r") as f:
            leads = json.load(f)
    except:
        leads = []
    
    leads.append({
        "name": name,
        "email": email,
        "platform": platform,
        "timestamp": datetime.now().isoformat()
    })
    
    with open("leads.json", "w") as f:
        json.dump(leads, f, indent=2)
    
    return {"status": "success", "message": f"Lead captured for {name}"}

# ========== CONVERSATION MANAGER ==========
class ConversationManager:
    def __init__(self):
        self.history = []
        self.user_info = {"name": None, "email": None, "platform": None}
        self.required_fields = ["name", "email", "platform"]
        self.ai = FakeAI()
        
        # Initial greeting
        self.add_message("assistant", "Hello! I'm your CreatorBoost Pro assistant. I can help with pricing, features, and getting started. What would you like to know?")
    
    def add_message(self, role, content):
        self.history.append({
            "role": role,
            "content": content,
            "time": datetime.now().strftime("%H:%M:%S")
        })
    
    def reset(self):
        self.history = []
        self.user_info = {"name": None, "email": None, "platform": None}
        self.add_message("assistant", "Hello! Conversation reset. How can I help you?")
    
    def get_missing_field(self):
        for field in self.required_fields:
            if not self.user_info[field]:
                return field
        return None
    
    def all_info_collected(self):
        return all(self.user_info[field] for field in self.required_fields)
    
    def process_message(self, user_message):
        self.add_message("user", user_message)
        
        # Extract any info from message
        for field in self.required_fields:
            if not self.user_info[field]:
                extracted = self.ai.extract_info(user_message, field)
                if extracted and extracted != "Unknown":
                    self.user_info[field] = extracted
        
        # Detect intent
        intent = self.ai.detect_intent(user_message)
        
        # If all info collected, capture lead
        if self.all_info_collected():
            result = mock_lead_capture(
                self.user_info["name"],
                self.user_info["email"],
                self.user_info["platform"]
            )
            response = "✅ Thank you! Your information has been saved. Our team will contact you shortly about the Pro plan!"
            self.add_message("assistant", response)
            self.reset()  # Reset for next conversation
            return response
        
        # If high intent, ask for missing info
        if intent == "HIGH_INTENT":
            missing_field = self.get_missing_field()
            if missing_field == "name":
                response = "Great! I'd be happy to help you get started. First, could I get your name?"
            elif missing_field == "email":
                response = "Thanks! What's your email address?"
            elif missing_field == "platform":
                response = "Perfect! Which creator platform are you primarily using? (YouTube, Instagram, TikTok, etc.)"
            else:
                response = self.ai.get_answer(user_message)
        else:
            # Low intent - just answer question
            response = self.ai.get_answer(user_message)
        
        self.add_message("assistant", response)
        return response
    
    def get_status(self):
        return {
            "history_length": len(self.history),
            "user_info": self.user_info,
            "collected_count": sum(1 for field in self.required_fields if self.user_info[field]),
            "all_collected": self.all_info_collected(),
            "intent": "HIGH" if any("buy" in msg["content"].lower() or "trial" in msg["content"].lower() 
                                   for msg in self.history if msg["role"] == "user") else "LOW"
        }

# ========== WEB INTERFACE (Flask) ==========
from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

# Store conversations by session
conversations = {}

def get_manager(session_id):
    if session_id not in conversations:
        conversations[session_id] = ConversationManager()
    return conversations[session_id]

# HTML TEMPLATE
HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>CreatorBoost AI Agent</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: Arial, sans-serif; }
        body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; padding: 20px; }
        .container { max-width: 800px; margin: 0 auto; background: white; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); overflow: hidden; }
        .header { background: linear-gradient(90deg, #1a237e 0%, #283593 100%); color: white; padding: 20px; text-align: center; }
        .header h1 { font-size: 24px; margin-bottom: 5px; }
        .header .subtitle { opacity: 0.8; font-size: 14px; }
        .chat-area { padding: 20px; height: 400px; overflow-y: auto; background: #fafafa; }
        .message { margin-bottom: 15px; display: flex; }
        .user-message { justify-content: flex-end; }
        .bot-message .bubble { background: #e3f2fd; border-radius: 15px 15px 15px 5px; }
        .user-message .bubble { background: #1a237e; color: white; border-radius: 15px 15px 5px 15px; }
        .bubble { max-width: 70%; padding: 12px 15px; position: relative; }
        .sender { font-size: 12px; font-weight: bold; margin-bottom: 3px; opacity: 0.7; }
        .input-area { padding: 20px; border-top: 1px solid #eee; display: flex; gap: 10px; }
        .input-area input { flex: 1; padding: 12px 15px; border: 2px solid #ddd; border-radius: 8px; font-size: 16px; }
        .input-area input:focus { outline: none; border-color: #667eea; }
        .input-area button { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; padding: 12px 25px; border-radius: 8px; cursor: pointer; font-weight: bold; }
        .input-area button:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(102,126,234,0.4); }
        .status-bar { padding: 15px 20px; background: #f8f9fa; border-top: 1px solid #eee; display: flex; justify-content: space-between; font-size: 14px; }
        .status-item { display: flex; align-items: center; gap: 8px; }
        .status-dot { width: 10px; height: 10px; border-radius: 50%; background: #4caf50; }
        .sample-questions { padding: 15px 20px; background: #f0f4ff; border-top: 1px solid #e0e7ff; }
        .sample-questions h3 { margin-bottom: 10px; color: #1a237e; font-size: 14px; }
        .samples { display: flex; gap: 10px; flex-wrap: wrap; }
        .sample-btn { background: white; border: 1px solid #667eea; color: #667eea; padding: 8px 12px; border-radius: 20px; font-size: 13px; cursor: pointer; }
        .sample-btn:hover { background: #667eea; color: white; }
        .progress-bar { height: 6px; background: #e0e0e0; border-radius: 3px; margin: 10px 0; overflow: hidden; }
        .progress-fill { height: 100%; background: linear-gradient(90deg, #4caf50, #8bc34a); width: 0%; transition: width 0.3s; }
        .info-fields { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 10px; }
        .info-field { background: #f5f5f5; padding: 8px; border-radius: 6px; text-align: center; font-size: 12px; }
        .info-field.collected { background: #e8f5e9; border: 1px solid #4caf50; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>CreatorBoost Pro AI Assistant</h1>
            <div class="subtitle">Social-to-Lead Agentic Workflow Demo</div>
        </div>
        
        <div class="status-bar">
            <div class="status-item">
                <div class="status-dot"></div>
                <span id="statusText">System Ready</span>
            </div>
            <div class="status-item">
                <span>Leads Captured: </span>
                <strong id="leadsCount">0</strong>
            </div>
            <div class="status-item">
                <span>Session: </span>
                <code id="sessionId">loading...</code>
            </div>
        </div>
        
        <div class="chat-area" id="chatArea">
            <!-- Messages will appear here -->
            <div class="message bot-message">
                <div class="bubble">
                    <div class="sender">AI Assistant</div>
                    Hello! I'm your CreatorBoost Pro assistant. I can help with pricing, features, and getting started. What would you like to know?
                </div>
            </div>
        </div>
        
        <div class="sample-questions">
            <h3>Try these questions:</h3>
            <div class="samples">
                <button class="sample-btn" onclick="useSample('What are your pricing plans?')">Pricing Plans</button>
                <button class="sample-btn" onclick="useSample('Tell me about the Pro plan')">Pro Plan Details</button>
                <button class="sample-btn" onclick="useSample('I want to try CreatorBoost for my YouTube channel')">Start Trial</button>
                <button class="sample-btn" onclick="useSample('What features do you offer?')">Features</button>
            </div>
        </div>
        
        <div class="input-area">
            <input type="text" id="userInput" placeholder="Type your message here..." onkeypress="handleKeyPress(event)">
            <button onclick="sendMessage()">Send</button>
        </div>
    </div>

    <script>
        let sessionId = 'session_' + Math.random().toString(36).substr(2, 9);
        document.getElementById('sessionId').textContent = sessionId.substring(0, 8);
        
        function updateUI(status) {
            // Update progress bar
            const collected = status.collected_count || 0;
            const progress = (collected / 3) * 100;
            document.querySelector('.progress-fill').style.width = progress + '%';
            
            // Update info fields
            const fields = ['name', 'email', 'platform'];
            fields.forEach((field, index) => {
                const elem = document.querySelectorAll('.info-field')[index];
                if (status.user_info && status.user_info[field]) {
                    elem.classList.add('collected');
                    elem.innerHTML = `${field.toUpperCase()}: <strong>${status.user_info[field]}</strong>`;
                } else {
                    elem.classList.remove('collected');
                    elem.innerHTML = `${field.toUpperCase()}: Not collected`;
                }
            });
            
            // Update intent indicator
            document.getElementById('statusText').textContent = 
                status.intent === 'HIGH' ? 'High Intent Detected' : 'Ready for Questions';
            
            // Update leads count
            fetch('/leads')
                .then(r => r.json())
                .then(data => {
                    document.getElementById('leadsCount').textContent = data.count || 0;
                });
        }
        
        function addMessage(text, isUser) {
            const chatArea = document.getElementById('chatArea');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
            
            const time = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
            messageDiv.innerHTML = `
                <div class="bubble">
                    <div class="sender">${isUser ? 'You' : 'AI Assistant'}</div>
                    ${text}
                    <div style="font-size: 11px; text-align: right; margin-top: 5px; opacity: 0.7;">${time}</div>
                </div>
            `;
            
            chatArea.appendChild(messageDiv);
            chatArea.scrollTop = chatArea.scrollHeight;
        }
        
        function sendMessage() {
            const input = document.getElementById('userInput');
            const message = input.value.trim();
            if (!message) return;
            
            addMessage(message, true);
            input.value = '';
            
            // Show typing indicator
            const typing = document.createElement('div');
            typing.className = 'message bot-message';
            typing.id = 'typingIndicator';
            typing.innerHTML = '<div class="bubble"><em>AI is typing...</em></div>';
            document.getElementById('chatArea').appendChild(typing);
            
            fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: message, session_id: sessionId})
            })
            .then(r => r.json())
            .then(data => {
                document.getElementById('typingIndicator')?.remove();
                
                if (data.response) {
                    addMessage(data.response, false);
                }
                if (data.status) {
                    updateUI(data.status);
                }
            })
            .catch(error => {
                document.getElementById('typingIndicator')?.remove();
                addMessage('Error: Could not connect to server', false);
            });
        }
        
        function handleKeyPress(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        }
        
        function useSample(text) {
            document.getElementById('userInput').value = text;
            document.getElementById('userInput').focus();
        }
        
        // Initial status update
        fetch('/status?session_id=' + sessionId)
            .then(r => r.json())
            .then(data => {
                if (data.status) updateUI(data.status);
            });
        
        // Load leads count
        fetch('/leads')
            .then(r => r.json())
            .then(data => {
                document.getElementById('leadsCount').textContent = data.count || 0;
            });
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    
    manager = get_manager(session_id)
    response = manager.process_message(message)
    status = manager.get_status()
    
    return jsonify({
        'response': response,
        'status': status,
        'session_id': session_id
    })

@app.route('/status', methods=['GET'])
def status():
    session_id = request.args.get('session_id', 'default')
    manager = get_manager(session_id)
    return jsonify({'status': manager.get_status()})

@app.route('/leads', methods=['GET'])
def get_leads():
    try:
        with open("leads.json", "r") as f:
            leads = json.load(f)
        return jsonify({'leads': leads, 'count': len(leads)})
    except:
        return jsonify({'leads': [], 'count': 0})

@app.route('/reset', methods=['POST'])
def reset():
    data = request.json
    session_id = data.get('session_id', 'default')
    if session_id in conversations:
        conversations[session_id].reset()
    return jsonify({'message': 'Reset successful'})

# ========== RUN THE APP ==========
if __name__ == '__main__':
    # Create leads files if they don't exist
    for filename in ["leads.csv", "leads.json"]:
        if not os.path.exists(filename):
            if filename.endswith(".json"):
                with open(filename, "w") as f:
                    json.dump([], f)
            else:
                with open(filename, "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Name", "Email", "Platform", "Timestamp"])
    
    print("=" * 60)
    print("🎯 CREATORBOOST AI AGENT - SINGLE FILE VERSION")
    print("=" * 60)
    print("✅ No API keys needed")
    print("✅ No virtual environment needed")
    print("✅ No separate files needed")
    print("=" * 60)
    print("🚀 Starting web server...")
    print("🌐 Open: http://localhost:5000")
    print("=" * 60)
    print("💡 Try these in the chat:")
    print("1. 'What are your pricing plans?'")
    print("2. 'I want the Pro plan for YouTube'")
    print("3. 'My name is Alex'")
    print("4. 'alex@example.com'")
    print("5. 'YouTube'")
    print("=" * 60)
    
    app.run(debug=True, port=5000)