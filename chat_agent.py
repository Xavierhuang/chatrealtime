import asyncio
import json
from typing import List, Dict, Any, AsyncGenerator
from openai import AsyncOpenAI
from config import Config

class ChatAgent:
    def __init__(self):
        try:
            self.client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)
        except TypeError:
            # Fallback for compatibility issues
            import httpx
            self.client = AsyncOpenAI(
                api_key=Config.OPENAI_API_KEY,
                http_client=httpx.AsyncClient()
            )
        self.conversation_history: List[Dict[str, str]] = []
        self.model = Config.OPENAI_MODEL
    
    def add_message(self, role: str, content: str):
        """Add a message to the conversation history."""
        self.conversation_history.append({"role": role, "content": content})
    
    def get_conversation_context(self) -> List[Dict[str, str]]:
        """Get the current conversation context for the API call."""
        return self.conversation_history.copy()
    
    def clear_conversation(self):
        """Clear the conversation history."""
        self.conversation_history = []
    
    async def get_response(self, user_message: str) -> str:
        """Get a single response from ChatGPT."""
        try:
            # Add user message to history
            self.add_message("user", user_message)
            
            # Get response from OpenAI
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=self.get_conversation_context(),
                max_tokens=1000,
                temperature=0.7
            )
            
            assistant_message = response.choices[0].message.content
            self.add_message("assistant", assistant_message)
            
            return assistant_message
            
        except Exception as e:
            error_message = f"Error getting response: {str(e)}"
            print(error_message)
            return error_message
    
    async def stream_response(self, user_message: str) -> AsyncGenerator[str, None]:
        """Stream response from ChatGPT in real-time."""
        try:
            # Add user message to history
            self.add_message("user", user_message)
            
            # Stream response from OpenAI
            stream = await self.client.chat.completions.create(
                model=self.model,
                messages=self.get_conversation_context(),
                max_tokens=1000,
                temperature=0.7,
                stream=True
            )
            
            full_response = ""
            async for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    full_response += content
                    yield content
            
            # Add complete response to history
            self.add_message("assistant", full_response)
            
        except Exception as e:
            error_message = f"Error streaming response: {str(e)}"
            print(error_message)
            yield error_message
    
    def get_conversation_summary(self) -> Dict[str, Any]:
        """Get a summary of the current conversation."""
        return {
            "message_count": len(self.conversation_history),
            "user_messages": len([msg for msg in self.conversation_history if msg["role"] == "user"]),
            "assistant_messages": len([msg for msg in self.conversation_history if msg["role"] == "assistant"]),
            "history": self.conversation_history
        }
