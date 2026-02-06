#!/usr/bin/env python3
"""
Buzz Web Interface
Simple Flask web app for chatting with Buzz

© 2026 BeeKings. All Rights Reserved.
"""

from flask import Flask, render_template, request, jsonify, session
from buzz import BuzzChatbot
import os
import secrets

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', secrets.token_hex(16))

# Store chatbot instances per session
chatbots = {}

def get_buzz():
    """Get or create Buzz instance for current session"""
    session_id = session.get('session_id')
    if not session_id:
        session_id = secrets.token_hex(8)
        session['session_id'] = session_id
    
    if session_id not in chatbots:
        chatbots[session_id] = BuzzChatbot(use_local=False)
    
    return chatbots[session_id]


@app.route('/')
def index():
    """Main chat interface"""
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Get Buzz response
        buzz = get_buzz()
        response = buzz.chat(user_message)
        
        return jsonify({
            'response': response,
            'timestamp': data.get('timestamp')
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/reset', methods=['POST'])
def reset():
    """Reset conversation"""
    try:
        buzz = get_buzz()
        buzz.reset()
        return jsonify({'status': 'ok'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.template_folder = 'templates'

# Create templates directory and index.html
def create_templates():
    """Create templates directory and HTML"""
    import os
    os.makedirs('templates', exist_ok=True)
    
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Buzz - Beekeeping Chatbot</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .chat-container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            width: 100%;
            max-width: 800px;
            height: 90vh;
            max-height: 700px;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .chat-header {
            background: linear-gradient(135deg, #FDB813 0%, #FF9500 100%);
            color: white;
            padding: 20px;
            text-align: center;
            border-radius: 20px 20px 0 0;
        }
        
        .chat-header h1 {
            font-size: 24px;
            margin-bottom: 5px;
        }
        
        .chat-header .subtitle {
            font-size: 14px;
            opacity: 0.9;
        }
        
        .chat-messages {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            background: #f5f5f5;
        }
        
        .message {
            margin-bottom: 15px;
            display: flex;
            animation: slideIn 0.3s ease;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .message.user {
            justify-content: flex-end;
        }
        
        .message-content {
            max-width: 70%;
            padding: 12px 16px;
            border-radius: 18px;
            word-wrap: break-word;
            white-space: pre-wrap;
        }
        
        .message.user .message-content {
            background: #667eea;
            color: white;
            border-bottom-right-radius: 4px;
        }
        
        .message.buzz .message-content {
            background: white;
            color: #333;
            border-bottom-left-radius: 4px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        
        .buzz-indicator {
            display: inline-block;
            font-weight: bold;
            color: #FDB813;
            margin-bottom: 5px;
        }
        
        .chat-input-container {
            padding: 20px;
            background: white;
            border-top: 1px solid #e0e0e0;
            display: flex;
            gap: 10px;
        }
        
        #userInput {
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #e0e0e0;
            border-radius: 25px;
            font-size: 14px;
            outline: none;
            transition: border-color 0.3s;
        }
        
        #userInput:focus {
            border-color: #667eea;
        }
        
        .btn {
            padding: 12px 24px;
            border: none;
            border-radius: 25px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .btn-send {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        
        .btn-send:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        .btn-send:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }
        
        .btn-reset {
            background: #f0f0f0;
            color: #666;
        }
        
        .btn-reset:hover {
            background: #e0e0e0;
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 10px;
            color: #666;
        }
        
        .loading.active {
            display: block;
        }
        
        .welcome-message {
            text-align: center;
            padding: 40px 20px;
            color: #666;
        }
        
        .welcome-message h2 {
            color: #FDB813;
            margin-bottom: 15px;
        }
        
        .welcome-message p {
            margin-bottom: 10px;
        }
        
        .example-questions {
            margin-top: 20px;
            text-align: left;
            display: inline-block;
        }
        
        .example-questions h3 {
            color: #333;
            margin-bottom: 10px;
            font-size: 16px;
        }
        
        .example-questions button {
            display: block;
            width: 100%;
            text-align: left;
            padding: 10px 15px;
            margin: 5px 0;
            background: white;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .example-questions button:hover {
            border-color: #667eea;
            background: #f8f9ff;
        }
    </style>
</head>
<body>
    <div class="chat-container">
        <div class="chat-header">
            <h1>🐝 Buzz - Your Beekeeping Expert</h1>
            <div class="subtitle">Ask me anything about bees, honey, and beekeeping!</div>
        </div>
        
        <div class="chat-messages" id="chatMessages">
            <div class="welcome-message">
                <h2>Welcome to Buzz!</h2>
                <p>I'm your friendly beekeeping expert, here to help with all your bee-related questions.</p>
                <p>Ask me about Varroa mites, hive inspection, seasonal management, honey harvesting, and more!</p>
                
                <div class="example-questions">
                    <h3>Try asking:</h3>
                    <button onclick="sendExample('How do I test for Varroa mites?')">How do I test for Varroa mites?</button>
                    <button onclick="sendExample('When should I inspect my hive in spring?')">When should I inspect my hive in spring?</button>
                    <button onclick="sendExample('Can I harvest honey in my first year?')">Can I harvest honey in my first year?</button>
                    <button onclick="sendExample('What does a spotty brood pattern mean?')">What does a spotty brood pattern mean?</button>
                </div>
            </div>
        </div>
        
        <div class="loading" id="loading">Buzz is thinking... 🐝</div>
        
        <div class="chat-input-container">
            <button class="btn btn-reset" onclick="resetConversation()">Reset</button>
            <input 
                type="text" 
                id="userInput" 
                placeholder="Ask Buzz about beekeeping..." 
                onkeypress="handleKeyPress(event)"
            />
            <button class="btn btn-send" id="sendBtn" onclick="sendMessage()">Send</button>
        </div>
    </div>
    
    <script>
        let isFirstMessage = true;
        
        function addMessage(content, isUser) {
            const messagesDiv = document.getElementById('chatMessages');
            
            // Remove welcome message on first real message
            if (isFirstMessage && isUser) {
                messagesDiv.innerHTML = '';
                isFirstMessage = false;
            }
            
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${isUser ? 'user' : 'buzz'}`;
            
            const contentDiv = document.createElement('div');
            contentDiv.className = 'message-content';
            
            if (!isUser) {
                const indicator = document.createElement('div');
                indicator.className = 'buzz-indicator';
                indicator.textContent = '🐝 Buzz';
                contentDiv.appendChild(indicator);
                contentDiv.appendChild(document.createElement('br'));
            }
            
            const textNode = document.createTextNode(content);
            contentDiv.appendChild(textNode);
            
            messageDiv.appendChild(contentDiv);
            messagesDiv.appendChild(messageDiv);
            
            // Scroll to bottom
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        async function sendMessage(message = null) {
            const input = document.getElementById('userInput');
            const sendBtn = document.getElementById('sendBtn');
            const loading = document.getElementById('loading');
            
            const userMessage = message || input.value.trim();
            if (!userMessage) return;
            
            // Clear input and disable button
            input.value = '';
            sendBtn.disabled = true;
            loading.classList.add('active');
            
            // Add user message
            addMessage(userMessage, true);
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        message: userMessage,
                        timestamp: new Date().toISOString()
                    })
                });
                
                const data = await response.json();
                
                if (data.error) {
                    addMessage(`Error: ${data.error}`, false);
                } else {
                    addMessage(data.response, false);
                }
            } catch (error) {
                addMessage(`Error: ${error.message}`, false);
            } finally {
                sendBtn.disabled = false;
                loading.classList.remove('active');
                input.focus();
            }
        }
        
        function sendExample(question) {
            sendMessage(question);
        }
        
        async function resetConversation() {
            if (!confirm('Reset conversation? This will clear all chat history.')) {
                return;
            }
            
            try {
                await fetch('/reset', { method: 'POST' });
                location.reload();
            } catch (error) {
                alert('Error resetting conversation');
            }
        }
        
        function handleKeyPress(event) {
            if (event.key === 'Enter') {
                sendMessage();
            }
        }
        
        // Focus input on load
        document.getElementById('userInput').focus();
    </script>
</body>
</html>'''
    
    with open('templates/index.html', 'w') as f:
        f.write(html_content)


if __name__ == '__main__':
    # Check for API key
    if not os.getenv('OPENAI_API_KEY'):
        print("⚠️  Warning: OPENAI_API_KEY not set!")
        print("Please set it with: export OPENAI_API_KEY='your-key-here'")
        print()
    
    # Create templates
    create_templates()
    
    print("=" * 60)
    print("🐝 Starting Buzz Web Interface 🐝")
    print("=" * 60)
    print("\nOpen your browser to: http://localhost:5000")
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
