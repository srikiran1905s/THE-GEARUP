# How to Run WrenchAI Application

## Quick Start Options

### Option 1: Double-click the batch file
- Double-click `run_wrenchai.bat` in the hackathon folder
- The application will start automatically

### Option 2: Run Python script
```bash
python start_app.py
```

### Option 3: Direct Streamlit command
```bash
streamlit run app.py
```

### Option 4: Using the launcher
```bash
python run_app.py
```

## What to Expect

1. **Application Startup**: The terminal will show startup messages
2. **Browser Opening**: Your default browser should open automatically
3. **URL**: If browser doesn't open, go to `http://localhost:8501`
4. **Login Screen**: You'll see the WrenchAI authentication page

## First Time Setup

### If you get import errors:
1. Run: `python install_deps.py`
2. This will install all required packages

### If you get Unicode errors:
1. Use `python start_app.py` (this bypasses Unicode issues)
2. Or use the batch file `run_wrenchai.bat`

## Application Features

### Authentication
- **Login**: Use any email/password (demo mode)
- **Signup**: Create account with specialization
- **Specializations**: Toyota Specialist, BMW Certified, etc.

### Main Features
- **Vehicle Database**: Browse 10 manufacturers with 5 models each
- **OBD-II Tools**: Diagnostic code scanning and analysis
- **AI Chat**: Intelligent troubleshooting assistant
- **Discussion Forum**: Reddit-style community discussions
- **Common Issues**: Track today's most common problems

## Troubleshooting

### If the app doesn't start:
1. Make sure you're in the hackathon directory
2. Check that Python is installed
3. Run `python install_deps.py` first

### If you get port errors:
1. Close any other Streamlit apps
2. Try a different port: `streamlit run app.py --server.port 8502`

### If browser doesn't open:
1. Manually go to `http://localhost:8501`
2. Check firewall settings

## Stopping the Application

- Press `Ctrl+C` in the terminal
- Or close the terminal window
- Or close the browser tab

## Application Structure

```
hackathon/
├── app.py                 # Main application
├── styles.css            # Custom styling
├── start_app.py         # Simple launcher
├── run_wrenchai.bat     # Windows batch file
├── components/          # Modular components
└── requirements.txt     # Dependencies
```

## Success!

Once running, you should see:
- WrenchAI login page
- Professional mechanic theme
- Dark mode interface
- Responsive design
- All features working

The application is now ready for use!
