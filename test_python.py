"""
Test Python environment and dependencies
"""

import sys
import subprocess
import os

def test_python():
    """Test Python installation"""
    print("Python Version:", sys.version)
    print("Python Executable:", sys.executable)
    print("Current Directory:", os.getcwd())
    print("Files in directory:", os.listdir("."))
    return True

def test_imports():
    """Test if we can import required modules"""
    try:
        import streamlit
        print("SUCCESS: Streamlit imported")
        return True
    except ImportError as e:
        print("ERROR: Streamlit not found:", e)
        return False

def test_typing_extensions():
    """Test typing_extensions specifically"""
    try:
        import typing_extensions
        print("SUCCESS: typing_extensions imported")
        return True
    except ImportError as e:
        print("ERROR: typing_extensions not found:", e)
        return False

def main():
    print("Testing Python Environment")
    print("=" * 30)
    
    test_python()
    print()
    
    if test_imports():
        print("Streamlit is available")
    else:
        print("Streamlit is NOT available")
    
    if test_typing_extensions():
        print("typing_extensions is available")
    else:
        print("typing_extensions is NOT available")
        print("Try: python -m pip install typing_extensions")

if __name__ == "__main__":
    main()
