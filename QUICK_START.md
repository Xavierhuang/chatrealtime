# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1. Setup (One-time)
```bash
# Run the setup script
python setup.py

# Or manually install dependencies
pip install -r requirements.txt
```

### 2. Configure API Key
Edit the `.env` file and add your OpenAI API key:
```bash
OPENAI_API_KEY=your_actual_api_key_here
```

### 3. Start Chatting!

**Option A: Web Interface (Recommended)**
```bash
python main.py
# Open http://localhost:8000 in your browser
```

**Option B: Command Line Demo**
```bash
python demo.py
```

**Option C: Proactive Features Demo**
```bash
python proactive_demo.py
```

## 🎯 Features

- ✅ **Real-time streaming** responses
- ✅ **Modern web interface** with WebSocket
- ✅ **Conversation history** and context
- ✅ **Mobile responsive** design
- ✅ **Auto-reconnection** if connection drops
- ✅ **Clear chat** and **summary** features
- 🚀 **Proactive AI** - initiates conversations and provides suggestions
- 🎯 **Context awareness** - analyzes conversation topics
- ⏰ **Daily check-ins** - remembers when you last chatted
- 💡 **Smart suggestions** - contextual recommendations

## 🚀 Proactive Features

### Web Interface
- **Proactive Button**: Click to have AI initiate conversation
- **Automatic Suggestions**: Appear after responses based on context
- **Context Analysis**: Built into every interaction

### Command Line
- Type `initiate` to trigger proactive conversation
- Type `summary` to see proactive insights
- AI provides contextual suggestions automatically

## 🔧 Troubleshooting

**"Error getting response"**
- Check your OpenAI API key is correct
- Ensure you have API credits
- Verify internet connection

**WebSocket connection fails**
- Make sure server is running (`python main.py`)
- Check port 8000 is not blocked
- Try refreshing the page

## 📱 Usage Tips

- **Enter** to send message, **Shift+Enter** for new line
- Use **Clear Chat** to reset conversation
- **Summary** shows conversation statistics and proactive insights
- **Proactive** button initiates AI conversation
- Works on mobile devices!

## 🎉 You're Ready!

Start chatting with your proactive AI assistant! The AI will:
- Remember your conversation context
- Provide relevant suggestions
- Initiate conversations when appropriate
- Offer daily check-ins and assistance

The interface is intuitive and the AI is proactive - it anticipates your needs!
