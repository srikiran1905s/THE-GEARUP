"""
Startup script for WrenchAI - Intelligent Mechanic Assistant
Run this script to start the Streamlit application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("SUCCESS: Requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error installing requirements: {e}")
        return False
    return True

def run_streamlit():
    """Run the Streamlit application"""
    try:
        print("Starting WrenchAI - Intelligent Mechanic Assistant...")
        print("The application will open in your default browser")
        print("If it doesn't open automatically, go to: http://localhost:8501")
        print("\n" + "="*60)
        
        # Run streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
        
    except KeyboardInterrupt:
        print("\nWrenchAI application stopped by user")
    except Exception as e:
        print(f"ERROR: Error running application: {e}")

def main():
    """Main startup function"""
    print("WrenchAI - Intelligent Mechanic Assistant")
    print("=" * 50)
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("ERROR: requirements.txt not found!")
        return
    
    # Install requirements
    print("Installing requirements...")
    if not install_requirements():
        return
    
    print("\nStarting application...")
    run_streamlit()

if __name__ == "__main__":
    main()
