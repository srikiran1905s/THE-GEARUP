# WrenchAI PowerShell Launcher
Write-Host "WrenchAI - Intelligent Mechanic Assistant" -ForegroundColor Green
Write-Host "=" * 50 -ForegroundColor Green

# Change to the correct directory
Set-Location "C:\Users\PIPPALLA SRI KIRAN\Desktop\hackathon"

Write-Host "Installing required packages..." -ForegroundColor Yellow
try {
    python -m pip install typing_extensions
    Write-Host "SUCCESS: Dependencies installed" -ForegroundColor Green
} catch {
    Write-Host "WARNING: Could not install dependencies, trying anyway..." -ForegroundColor Yellow
}

Write-Host "Starting WrenchAI application..." -ForegroundColor Green
Write-Host "The app will open at: http://localhost:8501" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop the application" -ForegroundColor Cyan
Write-Host "-" * 50 -ForegroundColor Green

try {
    python -m streamlit run app.py
} catch {
    Write-Host "ERROR: Could not start application" -ForegroundColor Red
    Write-Host "Make sure Python and Streamlit are installed" -ForegroundColor Red
}

Read-Host "Press Enter to exit"
