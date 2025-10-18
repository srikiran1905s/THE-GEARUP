"""
Installation script for WrenchAI dependencies
"""

import subprocess
import sys

def install_package(package):
    """Install a Python package"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"SUCCESS: {package} installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"FAIL: Error installing {package}: {e}")
        return False

def main():
    """Install required dependencies"""
    print("Installing WrenchAI dependencies...")
    print("=" * 40)
    
    # Core dependencies
    packages = [
        "streamlit",
        "pandas", 
        "numpy",
        "plotly",
        "Pillow",
        "requests",
        "python-dotenv",
        "typing_extensions"
    ]
    
    success_count = 0
    total_packages = len(packages)
    
    for package in packages:
        print(f"\nInstalling {package}...")
        if install_package(package):
            success_count += 1
    
    print(f"\nInstallation Results: {success_count}/{total_packages} packages installed successfully")
    
    if success_count == total_packages:
        print("SUCCESS: All dependencies installed!")
        print("You can now run: python run_app.py")
    else:
        print("WARNING: Some packages failed to install. Please check the errors above.")

if __name__ == "__main__":
    main()
