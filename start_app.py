"""
Simple startup script for WrenchAI - No Unicode characters
"""

import subprocess
import sys
import os

def main():
    print("WrenchAI - Intelligent Mechanic Assistant")
    print("=" * 50)
    print("Starting Streamlit application...")
    print("The app will open at: http://localhost:8501")
    print("Press Ctrl+C to stop the application")
    print("=" * 50)
    
    try:
        # Run streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\nApplication stopped by user")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
