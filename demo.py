#!/usr/bin/env python3
"""
Demo script for the Conversational AI Agent
This script demonstrates the chat agent functionality without the web interface.
"""

import asyncio
import sys
from chat_agent import ChatAgent
from config import Config

async def demo_chat():
    """Demo the chat functionality."""
    print("🤖 Conversational AI Agent Demo")
    print("=" * 50)
    
    # Check if API key is set
    if not Config.OPENAI_API_KEY or Config.OPENAI_API_KEY == "your_openai_api_key_here":
        print("❌ Please set your OpenAI API key in the .env file first!")
        print("Edit .env file and replace 'your_openai_api_key_here' with your actual API key.")
        return
    
    # Create chat agent
    agent = ChatAgent()
    print("✅ Chat agent initialized")
    print(f"📝 Using model: {Config.OPENAI_MODEL}")
    print("\n💬 Start chatting! (Type 'quit' to exit, 'clear' to clear history)")
    print("-" * 50)
    
    while True:
        try:
            # Get user input
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() == 'quit':
                print("👋 Goodbye!")
                break
            elif user_input.lower() == 'clear':
                agent.clear_conversation()
                print("🧹 Conversation history cleared!")
                continue
            elif user_input.lower() == 'summary':
                summary = agent.get_conversation_summary()
                print(f"\n📊 Conversation Summary:")
                print(f"   Total messages: {summary['message_count']}")
                print(f"   User messages: {summary['user_messages']}")
                print(f"   Assistant messages: {summary['assistant_messages']}")
                continue
            elif not user_input:
                continue
            
            # Get AI response
            print("🤖 AI: ", end="", flush=True)
            
            # Stream the response
            full_response = ""
            async for chunk in agent.stream_response(user_input):
                print(chunk, end="", flush=True)
                full_response += chunk
            
            print()  # New line after response
            
        except KeyboardInterrupt:
            print("\n\n👋 Demo interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please check your API key and internet connection.")

def main():
    """Main function."""
    try:
        asyncio.run(demo_chat())
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted. Goodbye!")

if __name__ == "__main__":
    main()
