"""
Test script for WrenchAI - Intelligent Mechanic Assistant
This script tests the basic functionality of the application
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    try:
        import streamlit as st
        print("PASS: Streamlit imported successfully")
        
        import pandas as pd
        print("PASS: Pandas imported successfully")
        
        import json
        print("PASS: JSON imported successfully")
        
        import uuid
        print("PASS: UUID imported successfully")
        
        from datetime import datetime
        print("PASS: Datetime imported successfully")
        
        return True
    except ImportError as e:
        print(f"FAIL: Import error: {e}")
        return False

def test_components():
    """Test if custom components can be imported"""
    try:
        from components.sidebar import render_sidebar
        print("PASS: Sidebar component imported successfully")
        
        from components.vehicle_database import render_vehicle_database
        print("PASS: Vehicle database component imported successfully")
        
        from components.chat_interface import render_chat_widget
        print("PASS: Chat interface component imported successfully")
        
        from components.obd_tools import render_obd_tools
        print("PASS: OBD tools component imported successfully")
        
        return True
    except ImportError as e:
        print(f"FAIL: Component import error: {e}")
        return False

def test_files():
    """Test if required files exist"""
    required_files = [
        "app.py",
        "styles.css",
        "requirements.txt",
        "README.md",
        "components/__init__.py",
        "components/sidebar.py",
        "components/vehicle_database.py",
        "components/chat_interface.py",
        "components/obd_tools.py"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"FAIL: Missing files: {missing_files}")
        return False
    else:
        print("PASS: All required files exist")
        return True

def main():
    """Run all tests"""
    print("Testing WrenchAI Application")
    print("=" * 40)
    
    tests = [
        ("File Structure", test_files),
        ("Module Imports", test_imports),
        ("Component Imports", test_components)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\nTesting {test_name}...")
        if test_func():
            print(f"PASS: {test_name}")
            passed += 1
        else:
            print(f"FAIL: {test_name}")
    
    print(f"\nTest Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("SUCCESS: All tests passed! The application is ready to run.")
        print("\nTo start the application, run: python run_app.py")
    else:
        print("WARNING: Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    main()
