# WrenchAI - Intelligent Mechanic Assistant

A comprehensive Streamlit application designed for automotive mechanics and technicians to diagnose, troubleshoot, and discuss vehicle issues with AI assistance.

## 🚗 Features

### Core Functionality
- **Vehicle Database**: Browse 10 major manufacturers with 5 models each
- **OBD-II Tools**: Scan codes, monitor live data, and manage diagnostic codes
- **Common Issues Tracker**: Real-time tracking of today's most common vehicle problems
- **AI Chat Assistant**: Intelligent chatbot for instant technical support
- **Discussion Forum**: Reddit-style community for mechanics to share knowledge

### Authentication System
- Secure login/signup with user profiles
- Specialization tracking (Toyota Specialist, BMW Certified, etc.)
- Experience level management (Apprentice to Shop Owner)
- Social login integration (Google, Facebook)

### Interactive Components
- **Manufacturer Grid**: Clickable logos with hover effects
- **Model Cards**: Expandable vehicle information with common issues
- **Issue Cards**: Interactive problem-solving guides
- **Floating Chat**: Always-accessible AI assistant
- **Discussion Tabs**: Problems & Troubleshooting, General, Common Issues, Technical Support

## 🛠️ Technical Stack

### Frontend
- **Streamlit**: Main application framework
- **Custom CSS**: Mechanic-themed styling with dark mode
- **Responsive Design**: Mobile and tablet optimized
- **Interactive Components**: Hover effects, animations, and transitions

### Backend
- **Python**: Core application logic
- **Session Management**: User authentication and state
- **Data Structures**: Vehicle database and discussion forum
- **Real-time Updates**: Dynamic content and user interactions

## 🎨 Design Theme

### Color Scheme
- **Primary**: #FF6B35 (Orange - mechanic theme)
- **Secondary**: #1E3A8A (Dark blue)
- **Background**: #0F172A (Dark slate)
- **Cards**: #1E293B (Dark blue-gray)
- **Text**: #F8FAFC (Light gray)

### Typography
- Clean, professional fonts optimized for workshop environments
- Bold headers for quick scanning
- High contrast for readability in various lighting conditions

## 📱 Responsive Design

### Mobile Optimization
- Touch-friendly buttons and interfaces
- Collapsible sidebar for small screens
- Optimized chat widget for mobile use
- Swipe-friendly navigation

### Tablet Support
- Grid layouts adapt to medium screens
- Enhanced touch targets
- Optimized spacing for tablet use

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hackathon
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
- **Brake**: Brake System Noise
- **Trans**: Transmission Shudder
- **P0420**: Cat Efficiency - Catalyst System Efficiency Below Threshold
- **P0442**: EVAP Leak - Evaporative Emission System Leak
- **Electrical**: Electrical System Issues
- **AC Issue**: Air Conditioning Problems

## 💬 Discussion Forum Features

### Reddit-Style Interactions
- **Upvote/Downvote**: Community-driven content ranking
- **Comments**: Threaded discussions on posts
- **Categories**: Organized by problem types
- **User Profiles**: Track contributions and expertise

### Discussion Categories
1. **Problems & Troubleshooting**: Specific vehicle issues
2. **General**: Automotive discussions and tips
3. **Common Issues**: Frequently encountered problems
4. **Technical Support**: Advanced diagnostic help

## 🔧 OBD-II Tools

### Diagnostic Features
- **Scan All Codes**: Comprehensive vehicle diagnostics
- **Code Database**: Searchable database of error codes
- **Live Data Monitor**: Real-time vehicle data streaming
- **Reset/Clear Codes**: Code management and clearing

## 🎤 AI Chat Assistant

### Features
- **Voice Input**: Microphone integration for hands-free operation
- **Text Chat**: Traditional text-based communication
- **Context Awareness**: Remembers conversation history
- **Quick Actions**: Fast access to common queries

### Use Cases
- Code interpretation and diagnosis
- Repair procedure guidance
- Parts identification and sourcing
- Technical specification lookup

## 🔐 Security Features

### Authentication
- Secure user registration and login
- Password strength validation
- Session management
- Social login integration

### Data Protection
- Local session storage
- No sensitive data persistence
- Secure form handling
- Input validation and sanitization

## 📈 Performance Optimization

### Loading Performance
- Lazy loading of vehicle data
- Optimized CSS animations
- Efficient state management
- Minimal external dependencies

### User Experience
- Smooth transitions and animations
- Responsive feedback for all interactions
- Error handling and user guidance
- Accessibility considerations

## 🛠️ Development

### Project Structure
```
hackathon/
├── app.py                 # Main Streamlit application
├── styles.css            # Custom CSS styling
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
└── components/           # Modular components (future)
    ├── sidebar.py
    ├── vehicle_database.py
    ├── chat_interface.py
    └── obd_tools.py
```

### Key Components
- **Authentication System**: User management and security
- **Vehicle Database**: Manufacturer and model information
- **Discussion Forum**: Community interaction platform
- **Chat Interface**: AI assistant integration
- **OBD-II Tools**: Diagnostic functionality

## 🚀 Future Enhancements

### Planned Features
- **Real OBD-II Integration**: Hardware connectivity
- **Image Recognition**: Photo-based diagnostics
- **Voice Commands**: Advanced voice interaction
- **Mobile App**: Native mobile application
- **API Integration**: Third-party service connections

### Technical Improvements
- **Database Integration**: Persistent data storage
- **User Management**: Advanced user profiles
- **Analytics**: Usage tracking and insights
- **Performance**: Optimization and caching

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

---

**WrenchAI** - Empowering mechanics with intelligent diagnostic tools and community knowledge sharing.
