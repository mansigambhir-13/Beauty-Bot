#!/usr/bin/env python3
"""
Test script to verify all imports work correctly
"""

import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.getcwd())

def test_imports():
    """Test all beauty bot imports"""
    
    print("🧪 Testing Beauty Bot Imports...")
    print("=" * 40)
    
    # Test 1: Basic imports
    try:
        import beauty_bot_config
        print("✅ beauty_bot_config imported successfully")
    except Exception as e:
        print(f"❌ beauty_bot_config failed: {e}")
    
    # Test 2: Beauty services package
    try:
        import beauty_services
        print("✅ beauty_services package imported successfully")
    except Exception as e:
        print(f"❌ beauty_services package failed: {e}")
    
    # Test 3: Face++ analyzer
    try:
        from beauty_services.facepp_analyzer import FacePPAnalyzer
        print("✅ FacePPAnalyzer imported successfully")
    except Exception as e:
        print(f"❌ FacePPAnalyzer failed: {e}")
    
    # Test 4: MongoDB manager
    try:
        from beauty_services.beauty_mongodb_manager import BeautyMongoDB
        print("✅ BeautyMongoDB imported successfully")  
    except Exception as e:
        print(f"❌ BeautyMongoDB failed: {e}")
    
    # Test 5: Main client
    try:
        from beauty_bot_client import EnhancedBeautyBotClient
        print("✅ EnhancedBeautyBotClient imported successfully")
    except Exception as e:
        print(f"❌ EnhancedBeautyBotClient failed: {e}")
    
    print("\n🎉 Import testing complete!")

if __name__ == "__main__":
    test_imports()
