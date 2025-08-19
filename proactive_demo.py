#!/usr/bin/env python3
"""
Proactive AI Agent Demo
This script demonstrates the proactive features of the conversational AI agent.
"""

import asyncio
import sys
from proactive_agent import ProactiveAgent
from config import Config

async def proactive_demo():
    """Demo the proactive chat functionality."""
    print("🤖 Proactive AI Agent Demo")
    print("=" * 50)
    
    # Check if API key is set
    if not Config.OPENAI_API_KEY or Config.OPENAI_API_KEY == "your_openai_api_key_here":
        print("❌ Please set your OpenAI API key in the .env file first!")
        print("Edit .env file and replace 'your_openai_api_key_here' with your actual API key.")
        return
    
    # Create proactive agent
    agent = ProactiveAgent()
    print("✅ Proactive agent initialized")
    print(f"📝 Using model: {Config.OPENAI_MODEL}")
    
    # Demo proactive initiation
    print("\n🚀 **Proactive Conversation Initiation**")
    print("-" * 50)
    proactive_message = await agent.initiate_conversation()
    print(f"🤖 AI: {proactive_message}")
    
    print("\n💬 **Interactive Chat with Proactive Features**")
    print("Commands: 'quit' to exit, 'clear' to clear history, 'initiate' for proactive message")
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
            elif user_input.lower() == 'initiate':
                proactive_message = await agent.initiate_conversation()
                print(f"🤖 AI: {proactive_message}")
                continue
            elif user_input.lower() == 'summary':
                summary = agent.get_conversation_summary()
                print(f"\n📊 **Proactive Insights:**")
                print(f"   Total messages: {summary['message_count']}")
                print(f"   User messages: {summary['user_messages']}")
                print(f"   Assistant messages: {summary['assistant_messages']}")
                print(f"   Topics detected: {summary['proactive_insights']['topics']}")
                print(f"   Suggested actions: {summary['proactive_insights']['suggested_actions']}")
                continue
            elif not user_input:
                continue
            
            # Get AI response with proactive features
            print("🤖 AI: ", end="", flush=True)
            
            # Stream the response with proactive suggestions
            full_response = ""
            async for chunk in agent.stream_response(user_input):
                print(chunk, end="", flush=True)
                full_response += chunk
            
            print()  # New line after response
            
            # Show proactive insights
            context = agent.analyze_conversation_context()
            if context["suggested_actions"]:
                print(f"\n💡 **Proactive Analysis:**")
                print(f"   Topics: {context['topics']}")
                print(f"   Engagement: {context['user_engagement']}")
                print(f"   Actions: {context['suggested_actions']}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Demo interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please check your API key and internet connection.")

async def showcase_proactive_features():
    """Showcase specific proactive features."""
    print("\n🎯 **Proactive Features Showcase**")
    print("=" * 50)
    
    agent = ProactiveAgent()
    
    # Feature 1: Context Analysis
    print("\n1️⃣ **Context Analysis**")
    agent.add_message("user", "I need help with my schedule")
    agent.add_message("user", "What's the weather like today?")
    context = agent.analyze_conversation_context()
    print(f"   Detected topics: {context['topics']}")
    print(f"   Suggested actions: {context['suggested_actions']}")
    
    # Feature 2: User Profile Management
    print("\n2️⃣ **User Profile Management**")
    agent.update_user_profile("name", "John")
    agent.update_user_profile("preferences", ["productivity", "weather"])
    print(f"   User profile: {agent.user_profile}")
    
    # Feature 3: Proactive Suggestions
    print("\n3️⃣ **Proactive Suggestions**")
    suggestions = await agent.get_suggestions(context)
    print("   Suggestions:")
    for i, suggestion in enumerate(suggestions, 1):
        print(f"   {i}. {suggestion}")
    
    # Feature 4: Daily Check-in
    print("\n4️⃣ **Daily Check-in System**")
    should_checkin = agent.should_check_in()
    print(f"   Should check in: {should_checkin}")
    if should_checkin:
        checkin_message = await agent.initiate_conversation()
        print(f"   Check-in message: {checkin_message}")

def main():
    """Main function."""
    try:
        asyncio.run(proactive_demo())
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted. Goodbye!")

if __name__ == "__main__":
    main()
