# 🔧 WrenchAI - Intelligent Mechanic Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A comprehensive Streamlit application designed for automotive mechanics and technicians to diagnose, troubleshoot, and discuss vehicle issues with AI assistance.

## 🚀 Live Demo

**Repository**: [https://github.com/srikiran1905s/THE-GEARUP](https://github.com/srikiran1905s/THE-GEARUP)

## 🎯 Features

### 🔐 Authentication System
- **Secure Login/Signup** with user profiles
- **Specialization Tracking** (Toyota Specialist, BMW Certified, etc.)
- **Experience Levels** (Apprentice to Shop Owner)
- **Social Login** integration ready

### 🚗 Vehicle Database
- **10 Major Manufacturers** with 5 models each (50 total vehicles)
- **Interactive Manufacturer Grid** with hover effects
- **Model Cards** with expandable information
- **Common Issues Tracking** for each vehicle

### 🔧 OBD-II Diagnostic Tools
- **Code Scanner** - Quick and comprehensive diagnostics
- **Code Database** - Searchable OBD-II error code library
- **Live Data Monitor** - Real-time vehicle parameter tracking
- **Code Reset** - Safe diagnostic code clearing

### 💬 AI Chat Assistant
- **Intelligent Responses** - Context-aware troubleshooting help
- **Error Code Interpretation** - P0171, P0300, P0420, P0442 support
- **Voice Integration** - Microphone input capability
- **Chat History** - Persistent conversation tracking

### 💬 Discussion Forum (Reddit-Style)
- **Post Creation** - Structured problem reporting
- **Voting System** - Community-driven content ranking
- **Threaded Comments** - Organized discussion threads
- **Categories** - Problems & Troubleshooting, General, Common Issues, Technical Support

## 🛠️ Technical Stack

- **Frontend**: Streamlit with custom CSS
- **Backend**: Python with modular components
- **Styling**: Professional mechanic theme with dark mode
- **Responsive**: Mobile and tablet optimized
- **Architecture**: Component-based modular design

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/srikiran1905s/THE-GEARUP.git
   cd THE-GEARUP
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Access the application**
   - Open your browser to `http://localhost:8501`
   - The application will load with the authentication screen

### Alternative Launch Methods

#### Windows Users
- **Double-click**: `run_wrenchai_simple.bat`
- **PowerShell**: Right-click `run_wrenchai.ps1` → "Run with PowerShell"

#### All Platforms
```bash
python start_app.py
```

## 📱 Application Screenshots

### Authentication Page
- Professional login/signup interface
- Specialization and experience level selection
- Social login integration

### Vehicle Database
- Interactive manufacturer grid
- Model cards with common issues
- Expandable vehicle information

### OBD-II Tools
- Diagnostic code scanning
- Live data monitoring
- Code database search

### AI Chat Assistant
- Intelligent troubleshooting help
- Voice input capability
- Context-aware responses

### Discussion Forum
- Reddit-style community interactions
- Voting and commenting system
- Category-based organization

## 🎨 Design Theme

### Color Scheme
- **Primary**: #FF6B35 (Orange - mechanic theme)
- **Secondary**: #1E3A8A (Dark blue)
- **Background**: #0F172A (Dark slate)
- **Cards**: #1E293B (Dark blue-gray)
- **Text**: #F8FAFC (Light gray)

### Features
- **Dark Mode** optimized for workshop environments
- **High Contrast** for readability in various lighting
- **Touch-Friendly** mobile interface
- **Smooth Animations** and hover effects

## 📊 Vehicle Database

### Supported Manufacturers
1. **Toyota** - Camry, Corolla, RAV4, Prius, Highlander
2. **Honda** - Civic, Accord, CR-V, Pilot, Fit
3. **Ford** - F-150, Mustang, Explorer, Escape, Focus
4. **BMW** - 3 Series, X5, 5 Series, X3, i3
5. **Mercedes** - C-Class, E-Class, GLC, S-Class, A-Class
6. **Hyundai** - Elantra, Sonata, Tucson, Santa Fe, Kona
7. **Nissan** - Altima, Sentra, Rogue, Pathfinder, Versa
8. **Chevrolet** - Silverado, Malibu, Equinox, Traverse, Cruze
9. **Volkswagen** - Jetta, Passat, Tiguan, Atlas, Golf
10. **Audi** - A4, Q5, A6, Q7, A3

### Common Issues Tracking
- **P0171**: Lean Code - System Too Lean Bank 1
- **P0300**: Misfire - Random/Multiple Cylinder Misfire
- **P0420**: Cat Efficiency - Catalyst System Efficiency Below Threshold
- **P0442**: EVAP Leak - Evaporative Emission System Leak
- **Brake Issues**: Noise and performance problems
- **Transmission**: Shudder and shifting issues
- **Electrical**: System and component failures
- **AC Issues**: Air conditioning problems

## 🔧 OBD-II Integration

### Diagnostic Capabilities
- **Code Scanning**: Comprehensive vehicle diagnostics
- **Live Monitoring**: Real-time parameter tracking
- **Code Database**: Searchable error code library
- **Reset Functions**: Safe code clearing with warnings

### Supported Protocols
- **ISO 9141-2**: Older vehicle communication
- **ISO 14230-4**: KWP2000 protocol
- **ISO 15765-4**: CAN bus communication

## 💬 Community Features

### Discussion Forum
- **Post Creation**: Structured problem reporting
- **Voting System**: Community-driven content ranking
- **Threaded Comments**: Organized discussion threads
- **Category Filtering**: Organized by problem type

### User Interaction
- **Profile Management**: Specialization and experience tracking
- **Reputation System**: Community recognition
- **Knowledge Sharing**: Collaborative problem solving
- **Expert Identification**: Skill-based user categorization

## 🎯 Target Users

### Primary Users
- **Automotive Mechanics**: Professional repair technicians
- **Shop Owners**: Service center managers
- **Technical Specialists**: Brand-specific experts
- **Apprentices**: Learning mechanics

### Use Cases
- **Diagnostic Support**: Error code interpretation
- **Repair Guidance**: Step-by-step procedures
- **Parts Identification**: Component recognition
- **Community Learning**: Knowledge sharing
- **Problem Tracking**: Issue documentation

## 🚀 Future Enhancements

### Planned Features
- **Real OBD-II Hardware**: Physical device integration
- **Image Recognition**: Photo-based diagnostics
- **Advanced AI**: Machine learning diagnostics
- **Mobile App**: Native mobile application
- **API Integration**: Third-party service connections

### Technical Improvements
- **Database Integration**: Persistent data storage
- **Performance Optimization**: Caching and efficiency
- **Security Enhancements**: Advanced authentication
- **Analytics**: Usage tracking and insights

## 📈 Performance Metrics

### User Engagement
- **Active Users**: Daily mechanic usage
- **Problem Resolution**: Successful diagnoses
- **Community Growth**: Forum participation
- **Knowledge Sharing**: Solution contributions

### Technical Performance
- **Load Times**: Fast application startup
- **Responsiveness**: Smooth user interactions
- **Reliability**: Consistent functionality
- **Accessibility**: Cross-device compatibility

## 🛠️ Development

### Project Structure
```
THE-GEARUP/
├── app.py                 # Main Streamlit application
├── styles.css            # Custom CSS styling
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
├── components/          # Modular components
│   ├── sidebar.py       # Navigation and tools
│   ├── vehicle_database.py  # Vehicle grid and models
│   ├── chat_interface.py   # AI chat widget
│   └── obd_tools.py     # OBD-II functionality
├── run_wrenchai_simple.bat  # Windows launcher
├── run_wrenchai.ps1     # PowerShell script
└── start_app.py         # Python launcher
```

### Key Components
- **Authentication System**: User management and security
- **Vehicle Database**: Manufacturer and model information
- **Discussion Forum**: Community interaction platform
- **Chat Interface**: AI assistant integration
- **OBD-II Tools**: Diagnostic functionality

## 🤝 Contributing

### Development Guidelines
1. Follow the existing code structure
2. Maintain the mechanic theme in styling
3. Ensure mobile responsiveness
4. Test all interactive components
5. Document new features

### Code Standards
- Python PEP 8 compliance
- Clear variable and function naming
- Comprehensive comments
- Error handling for all user inputs

## 📄 License

This project is developed for educational and professional use in automotive diagnostics and repair.

## 🆘 Support

For technical support or feature requests, please refer to the discussion forum within the application or contact the development team.

## 🏆 Project Achievements

### Completed Features
✅ **Complete Authentication System**
✅ **10 Manufacturer Database with 50 Models**
✅ **OBD-II Diagnostic Tools**
✅ **AI Chat Assistant**
✅ **Reddit-Style Discussion Forum**
✅ **Professional Mechanic Theme**
✅ **Responsive Mobile Design**
✅ **Modular Component Architecture**
✅ **Comprehensive Documentation**
✅ **Test Suite and Installation Scripts**

### Technical Excellence
- **Clean Code**: Well-organized and documented
- **User Experience**: Intuitive and professional
- **Performance**: Optimized for workshop environments
- **Maintainability**: Modular and extensible design
- **Documentation**: Comprehensive guides and examples

---

**WrenchAI** - Empowering mechanics with intelligent diagnostic tools and community knowledge sharing.

**Repository**: [https://github.com/srikiran1905s/THE-GEARUP](https://github.com/srikiran1905s/THE-GEARUP)