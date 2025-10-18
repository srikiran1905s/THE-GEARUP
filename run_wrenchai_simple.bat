@echo off
cd /d "C:\Users\PIPPALLA SRI KIRAN\Desktop\hackathon"
echo Starting WrenchAI Application...
echo.
echo Installing required packages...
python -m pip install typing_extensions
echo.
echo Starting Streamlit application...
echo The app will open at: http://localhost:8501
echo Press Ctrl+C to stop the application
echo.
python -m streamlit run app.py
pause
