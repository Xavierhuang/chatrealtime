# ChatRealTime - Proactive Conversational AI Agent

A real-time conversational AI agent built with Python, FastAPI, and ChatGPT's API. Features a modern web interface with WebSocket support for streaming responses and **proactive AI capabilities**.

## 🚀 Live Demo

Visit the live demo: [Coming Soon]

## ✨ Features

- 🤖 **Real-time Chat**: WebSocket-based communication for instant responses
- 🚀 **Proactive AI**: Initiates conversations and provides contextual suggestions
- 📱 **Modern UI**: Beautiful, responsive web interface
- 🔄 **Streaming Responses**: See AI responses being generated in real-time
- 💬 **Conversation History**: Maintains context throughout the conversation
- 🧹 **Clear Chat**: Reset conversation history
- 📊 **Conversation Summary**: View chat statistics and history
- 🔌 **Auto-reconnection**: Automatically reconnects if connection is lost
- 📱 **Mobile Responsive**: Works perfectly on all devices
- 🎯 **Context Awareness**: Analyzes conversation topics and user preferences
- ⏰ **Daily Check-ins**: Proactive daily greetings and assistance offers
- 💡 **Smart Suggestions**: Contextual recommendations based on conversation
- 🕐 **Idle Detection**: Gentle check-ins after 30 seconds of inactivity



## Prerequisites

- Python 3.8 or higher
- OpenAI API key

## Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**:
   
   Create a `.env` file in the project root:
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-3.5-turbo
   DEBUG=False
   HOST=0.0.0.0
   PORT=8000
   ```

   **Important**: Replace `your_openai_api_key_here` with your actual OpenAI API key.

## Usage

1. **Start the server**:
   ```bash
   python main.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:8000
   ```

3. **Start chatting** with the AI agent!

### Proactive Features

- **Proactive Button**: Click the "Proactive" button to have the AI initiate a conversation
- **Contextual Suggestions**: The AI automatically provides relevant suggestions based on your conversation
- **Daily Check-ins**: The AI remembers when you last chatted and provides appropriate greetings
- **Topic Analysis**: The AI analyzes conversation topics to provide better assistance

### Demo Scripts

- **Regular Demo**: `python demo.py` - Basic chat functionality
- **Proactive Demo**: `python proactive_demo.py` - Showcases proactive features

## API Endpoints

- `GET /` - Main chat interface
- `GET /api/health` - Health check endpoint
- `WebSocket /ws/{client_id}` - Real-time chat connection

## Project Structure

```
conversationalAIwithChatgpt/
├── main.py              # FastAPI application
├── proactive_agent.py   # Proactive AI agent
├── chat_agent.py        # Basic ChatGPT integration
├── config.py            # Configuration management
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── demo.py             # Basic chat demo
├── proactive_demo.py   # Proactive features demo
├── templates/
│   └── chat.html       # Main chat interface
└── static/
    ├── css/
    │   └── style.css   # Modern styling
    └── js/
        └── chat.js     # Frontend JavaScript
```

## Configuration Options

You can customize the application by modifying the `.env` file:

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `OPENAI_MODEL`: ChatGPT model to use (default: gpt-3.5-turbo)
- `DEBUG`: Enable debug mode (default: False)
- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)

## Features in Detail

### Real-time Streaming
The application uses WebSocket connections to stream ChatGPT responses in real-time, providing a smooth chat experience similar to ChatGPT's web interface.

### Conversation Management
- Each WebSocket connection maintains its own conversation history
- Context is preserved throughout the session
- Clear chat functionality resets the conversation

### Modern UI/UX
- Gradient backgrounds and smooth animations
- Responsive design that works on all screen sizes
- Typing indicators and connection status
- Auto-scrolling chat interface

### Error Handling
- Graceful handling of API errors
- Automatic WebSocket reconnection
- User-friendly error messages

## Troubleshooting

### Common Issues

1. **"Error getting response"**
   - Check your OpenAI API key is correct
   - Ensure you have sufficient API credits
   - Verify internet connection

2. **WebSocket connection fails**
   - Check if the server is running
   - Ensure port 8000 is not blocked
   - Try refreshing the page

3. **Slow responses**
   - This is normal for AI responses
   - Consider using a faster model like gpt-3.5-turbo
   - Check your internet connection

### Getting Help

If you encounter issues:
1. Check the browser console for error messages
2. Verify your `.env` file configuration
3. Ensure all dependencies are installed correctly

## Security Notes

- Never commit your `.env` file to version control
- Keep your OpenAI API key secure
- The application runs on localhost by default for development

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application!
