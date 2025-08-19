#!/usr/bin/env python3
"""
Test script to verify the Conversational AI Agent setup
"""

import os
import sys
import importlib

def test_imports():
    """Test if all required modules can be imported."""
    print("🔍 Testing imports...")
    
    required_modules = [
        'fastapi',
        'uvicorn', 
        'openai',
        'jinja2',
        'dotenv',
        'websockets',
        'aiofiles'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        return False
    
    print("✅ All imports successful!")
    return True

def test_config():
    """Test configuration loading."""
    print("\n🔍 Testing configuration...")
    
    try:
        from config import Config
        print("✅ Config module imported successfully")
        
        # Test if API key is set (even if it's the placeholder)
        if hasattr(Config, 'OPENAI_API_KEY'):
            print("✅ OpenAI API key configuration found")
        else:
            print("❌ OpenAI API key configuration missing")
            return False
            
        return True
    except Exception as e:
        print(f"❌ Config test failed: {e}")
        return False

def test_chat_agent():
    """Test chat agent initialization."""
    print("\n🔍 Testing chat agent...")
    
    try:
        from chat_agent import ChatAgent
        print("✅ ChatAgent class imported successfully")
        
        # Test agent creation (this won't actually connect to OpenAI)
        agent = ChatAgent()
        print("✅ ChatAgent instance created successfully")
        
        return True
    except Exception as e:
        print(f"❌ Chat agent test failed: {e}")
        return False

def test_env_file():
    """Test if .env file exists and has required fields."""
    print("\n🔍 Testing .env file...")
    
    env_file = ".env"
    if not os.path.exists(env_file):
        print("❌ .env file not found")
        return False
    
    print("✅ .env file exists")
    
    try:
        with open(env_file, 'r') as f:
            content = f.read()
        
        required_keys = ['OPENAI_API_KEY', 'OPENAI_MODEL']
        missing_keys = []
        
        for key in required_keys:
            if key not in content:
                missing_keys.append(key)
        
        if missing_keys:
            print(f"❌ Missing keys in .env: {', '.join(missing_keys)}")
            return False
        
        print("✅ .env file contains required keys")
        return True
    except Exception as e:
        print(f"❌ Error reading .env file: {e}")
        return False

def main():
    """Main test function."""
    print("🧪 Testing Conversational AI Agent Setup")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_config,
        test_chat_agent,
        test_env_file
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your setup is ready.")
        print("\nTo start the application:")
        print("1. Edit .env file and add your OpenAI API key")
        print("2. Run: python main.py")
        print("3. Open: http://localhost:8000")
    else:
        print("❌ Some tests failed. Please check the setup.")
        print("\nTry running: python setup.py")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
