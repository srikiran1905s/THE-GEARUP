"""
Fix dependencies and run WrenchAI application
"""

import subprocess
import sys
import os

def install_typing_extensions():
    """Install typing_extensions module"""
    try:
        print("Installing typing_extensions...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "typing_extensions"])
        print("SUCCESS: typing_extensions installed")
        return True
    except Exception as e:
        print(f"ERROR: Could not install typing_extensions: {e}")
        return False

def run_app():
    """Run the Streamlit application"""
    try:
        print("Starting WrenchAI application...")
        print("The app will open at: http://localhost:8501")
        print("Press Ctrl+C to stop")
        print("-" * 50)
        
        # Run streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\nApplication stopped by user")
    except Exception as e:
        print(f"ERROR: {e}")

def main():
    print("WrenchAI - Fix and Run")
    print("=" * 30)
    
    # Try to install typing_extensions first
    if install_typing_extensions():
        print("Dependencies fixed, starting application...")
        run_app()
    else:
        print("Trying to run anyway...")
        run_app()

if __name__ == "__main__":
    main()
