from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import json
import asyncio
import time
from proactive_agent import ProactiveAgent
from config import Config

app = FastAPI(title="Conversational AI Agent", version="1.0.0")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

# Store active connections
active_connections: dict = {}

@app.get("/", response_class=HTMLResponse)
async def get_chat_page(request: Request):
    """Serve the main chat interface."""
    return templates.TemplateResponse("chat.html", {"request": request})

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    """Handle WebSocket connections for real-time chat."""
    await websocket.accept()
    active_connections[client_id] = websocket
    
    # Create a new proactive agent for this connection
    chat_agent = ProactiveAgent()
    last_activity = time.time()
    
    try:
        while True:
            # Check for idle timeout
            current_time = time.time()
            if current_time - last_activity > chat_agent.proactive_triggers["idle_timeout"]:
                # User has been idle, send proactive message
                idle_message = await chat_agent.check_idle_and_respond()
                if idle_message:
                    await websocket.send_text(json.dumps({
                        "type": "proactive",
                        "content": idle_message
                    }))
                    last_activity = current_time  # Reset timer after proactive message
            
                        # Receive message from client with timeout
            try:
                data = await asyncio.wait_for(websocket.receive_text(), timeout=1.0)
                message_data = json.loads(data)
                last_activity = time.time()  # Update last activity time
                
                if message_data["type"] == "message":
                    user_message = message_data["content"]
                    
                    # Send acknowledgment
                    await websocket.send_text(json.dumps({
                        "type": "status",
                        "content": "Processing..."
                    }))
                    
                    # Stream response from ChatGPT
                    full_response = ""
                    async for chunk in chat_agent.stream_response(user_message):
                        full_response += chunk
                        await websocket.send_text(json.dumps({
                            "type": "chunk",
                            "content": chunk
                        }))
                    
                    # Send completion signal
                    await websocket.send_text(json.dumps({
                        "type": "complete",
                        "content": full_response
                    }))
                    
                elif message_data["type"] == "clear":
                    chat_agent.clear_conversation()
                    await websocket.send_text(json.dumps({
                        "type": "status",
                        "content": "Conversation cleared"
                    }))
                    
                elif message_data["type"] == "summary":
                    summary = chat_agent.get_conversation_summary()
                    await websocket.send_text(json.dumps({
                        "type": "summary",
                        "content": summary
                    }))
                elif message_data["type"] == "initiate":
                    # Proactive conversation initiation
                    proactive_message = await chat_agent.initiate_conversation()
                    await websocket.send_text(json.dumps({
                        "type": "proactive",
                        "content": proactive_message
                    }))
                elif message_data["type"] == "update_profile":
                    # Update user profile for proactive features
                    chat_agent.update_user_profile(
                        message_data.get("key", ""),
                        message_data.get("value", "")
                    )
                    await websocket.send_text(json.dumps({
                        "type": "status",
                        "content": "Profile updated"
                    }))
            except asyncio.TimeoutError:
                # No message received within timeout, continue to check for idle
                continue
                
    except WebSocketDisconnect:
        if client_id in active_connections:
            del active_connections[client_id]
    except Exception as e:
        await websocket.send_text(json.dumps({
            "type": "error",
            "content": f"Error: {str(e)}"
        }))

@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "message": "Chat Agent is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=Config.HOST,
        port=Config.PORT,
        reload=Config.DEBUG
    )
