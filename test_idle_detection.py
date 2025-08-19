#!/usr/bin/env python3
"""
Test script for idle detection feature
"""

import asyncio
import time
from proactive_agent import ProactiveAgent
from config import Config

async def test_idle_detection():
    """Test the idle detection feature."""
    print("🧪 Testing Idle Detection Feature")
    print("=" * 50)
    
    # Create agent
    agent = ProactiveAgent()
    print("✅ ProactiveAgent created successfully")
    print(f"⏰ Idle timeout set to: {agent.proactive_triggers['idle_timeout']} seconds")
    
    # Test 1: Initial state
    print("\n1️⃣ Testing initial state...")
    is_idle = agent.is_idle()
    print(f"   Is idle initially: {is_idle}")
    
    # Test 2: Add a message and check idle
    print("\n2️⃣ Testing after adding a message...")
    agent.add_message("user", "Hello, how are you?")
    is_idle = agent.is_idle()
    print(f"   Is idle after message: {is_idle}")
    
    # Test 3: Wait and check idle (should not be idle after 4 seconds with 30s timeout)
    print("\n3️⃣ Testing idle detection after waiting...")
    print("   Waiting 4 seconds...")
    await asyncio.sleep(4)
    
    is_idle = agent.is_idle()
    print(f"   Is idle after 4 seconds: {is_idle}")
    
    if not is_idle:
        print("   ✅ Idle detection working correctly! (not idle yet)")
        
        # Test 4: Wait longer to trigger idle
        print("\n4️⃣ Testing idle detection after longer wait...")
        print("   Waiting 35 seconds to trigger idle...")
        await asyncio.sleep(35)
        
        is_idle = agent.is_idle()
        print(f"   Is idle after 35 seconds: {is_idle}")
        
        if is_idle:
            print("   ✅ Idle detection triggered correctly!")
            
            # Test 5: Generate idle message
            print("\n5️⃣ Testing idle message generation...")
            idle_message = await agent.generate_idle_message()
            print(f"   Idle message: {idle_message}")
            
            # Test 6: Check idle and respond
            print("\n6️⃣ Testing check_idle_and_respond...")
            response = await agent.check_idle_and_respond()
            print(f"   Response: {response}")
        else:
            print("   ❌ Idle detection not working as expected")
    else:
        print("   ❌ Idle detection triggered too early")
    
    # Test 7: Reset activity and test again
    print("\n7️⃣ Testing after resetting activity...")
    agent.add_message("user", "I'm back!")
    is_idle = agent.is_idle()
    print(f"   Is idle after new message: {is_idle}")
    
    print("\n🎉 Idle detection test completed!")

async def demo_idle_behavior():
    """Demo the idle behavior in a more realistic scenario."""
    print("\n🚀 **Idle Behavior Demo**")
    print("=" * 50)
    
    agent = ProactiveAgent()
    print("✅ Agent created with 30-second idle timeout")
    
    # Simulate conversation
    print("\n💬 Starting conversation...")
    agent.add_message("user", "Hi there!")
    agent.add_message("assistant", "Hello! How can I help you today?")
    agent.add_message("user", "I need help with Python programming")
    
    print("   Conversation started...")
    print("   Waiting for idle timeout...")
    
    # Check idle status every 10 seconds
    for i in range(4):
        await asyncio.sleep(10)
        is_idle = agent.is_idle()
        print(f"   After {(i+1)*10}s: {'IDLE' if is_idle else 'Active'}")
        
        if is_idle:
            idle_message = await agent.generate_idle_message()
            print(f"   🤖 AI: {idle_message}")
            break
    
    print("\n✅ Idle behavior demo completed!")

def main():
    """Main function."""
    try:
        asyncio.run(test_idle_detection())
        asyncio.run(demo_idle_behavior())
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
