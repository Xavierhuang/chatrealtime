#!/usr/bin/env python3
"""
Simple demo to show idle detection feature
"""

import asyncio
from proactive_agent import ProactiveAgent

async def simple_idle_demo():
    """Simple demo of idle detection."""
    print("⏰ Idle Detection Demo")
    print("=" * 40)
    
    agent = ProactiveAgent()
    print("✅ Agent created with 3-second idle timeout")
    
    # Start conversation
    print("\n💬 Starting conversation...")
    agent.add_message("user", "Hi! I'm here to test the idle detection")
    agent.add_message("assistant", "Hello! I'll help you test the idle detection feature.")
    
    print("   Conversation started...")
    print("   Now I'll wait and see if the AI detects when you're idle...")
    
    # Simulate waiting
    for i in range(5):
        await asyncio.sleep(1)
        print(f"   {i+1} second{'s' if i != 0 else ''} passed...")
        
        if agent.is_idle():
            print("   🎯 AI detected you're idle!")
            idle_message = await agent.generate_idle_message()
            print(f"   🤖 AI: {idle_message}")
            break
    
    print("\n✅ Idle detection demo completed!")
    print("\n💡 In the web interface, the AI will automatically send")
    print("   proactive messages when you don't interact for 3 seconds.")

def main():
    """Main function."""
    try:
        asyncio.run(simple_idle_demo())
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted. Goodbye!")

if __name__ == "__main__":
    main()
