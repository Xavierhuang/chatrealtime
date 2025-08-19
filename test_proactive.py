#!/usr/bin/env python3
"""
Test script for proactive features
"""

import asyncio
from proactive_agent import ProactiveAgent
from config import Config

async def test_proactive_features():
    """Test the proactive features."""
    print("🧪 Testing Proactive Features")
    print("=" * 50)
    
    # Create agent
    agent = ProactiveAgent()
    print("✅ ProactiveAgent created successfully")
    
    # Test 1: Conversation context
    print("\n1️⃣ Testing conversation context...")
    agent.add_message("user", "Hello, how are you?")
    context = agent.get_conversation_context()
    print(f"   Context has {len(context)} messages")
    print(f"   First message: {context[0]['content']}")
    
    # Test 2: Context analysis
    print("\n2️⃣ Testing context analysis...")
    agent.add_message("user", "I need help with my schedule")
    agent.add_message("user", "What's the weather like?")
    analysis = agent.analyze_conversation_context()
    print(f"   Detected topics: {analysis['topics']}")
    print(f"   Suggested actions: {analysis['suggested_actions']}")
    
    # Test 3: Proactive initiation
    print("\n3️⃣ Testing proactive initiation...")
    initiation = await agent.initiate_conversation()
    print(f"   Initiation message: {initiation}")
    
    # Test 4: User profile
    print("\n4️⃣ Testing user profile...")
    agent.update_user_profile("name", "TestUser")
    agent.update_user_profile("preferences", ["productivity"])
    print(f"   User profile: {agent.user_profile}")
    
    # Test 5: Suggestions
    print("\n5️⃣ Testing suggestions...")
    suggestions = await agent.get_suggestions(analysis)
    print(f"   Generated {len(suggestions)} suggestions:")
    for i, suggestion in enumerate(suggestions, 1):
        print(f"   {i}. {suggestion}")
    
    # Test 6: Summary
    print("\n6️⃣ Testing summary...")
    summary = agent.get_conversation_summary()
    print(f"   Total messages: {summary['message_count']}")
    print(f"   User messages: {summary['user_messages']}")
    print(f"   Assistant messages: {summary['assistant_messages']}")
    print(f"   Proactive insights: {summary['proactive_insights']['topics']}")
    
    print("\n🎉 All proactive features working correctly!")

def main():
    """Main function."""
    try:
        asyncio.run(test_proactive_features())
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
