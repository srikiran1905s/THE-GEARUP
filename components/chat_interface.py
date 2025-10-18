"""
Chat Interface component for WrenchAI - Floating chat widget with AI assistant
"""

import streamlit as st
import uuid
from datetime import datetime

def render_chat_widget():
    """Render the floating chat widget"""
    if st.session_state.chat_open:
        st.markdown("""
        <div class="chat-widget open">
            <div class="chat-header">
                <h4>💬 WrenchAI Assistant</h4>
                <button onclick="toggleChat()">−</button>
            </div>
            <div class="chat-messages">
                <div class="message bot">Hello! How can I help you with your vehicle today?</div>
            </div>
            <div class="chat-input">
                <input type="text" placeholder="Type your repair question..." />
                <button>🎤</button>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="chat-widget closed" onclick="toggleChat()">
            <span>💬 Ask me anything...</span>
        </div>
        """, unsafe_allow_html=True)

def render_chat_interface():
    """Render the main chat interface when opened"""
    st.markdown("## 💬 WrenchAI Assistant")
    
    # Chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = [
            {"role": "bot", "message": "Hello! I'm your WrenchAI assistant. How can I help you with your vehicle today?", "timestamp": datetime.now()}
        ]
    
    # Display chat history
    for chat in st.session_state.chat_history:
        if chat["role"] == "bot":
            st.markdown(f"""
            <div class="message bot">
                <strong>WrenchAI:</strong> {chat["message"]}
                <small>{chat["timestamp"].strftime("%H:%M")}</small>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="message user">
                <strong>You:</strong> {chat["message"]}
                <small>{chat["timestamp"].strftime("%H:%M")}</small>
            </div>
            """, unsafe_allow_html=True)
    
    # Chat input
    with st.form("chat_form", clear_on_submit=True):
        col1, col2 = st.columns([4, 1])
        
        with col1:
            user_input = st.text_input("Type your message...", placeholder="Ask about error codes, repairs, or diagnostics")
        
        with col2:
            submit_chat = st.form_submit_button("Send")
            voice_input = st.form_submit_button("🎤")
        
        if submit_chat and user_input:
            # Add user message to history
            st.session_state.chat_history.append({
                "role": "user", 
                "message": user_input, 
                "timestamp": datetime.now()
            })
            
            # Generate bot response
            bot_response = generate_bot_response(user_input)
            st.session_state.chat_history.append({
                "role": "bot", 
                "message": bot_response, 
                "timestamp": datetime.now()
            })
            
            st.rerun()
        
        if voice_input:
            st.info("Voice input functionality would be implemented here")

def generate_bot_response(user_input):
    """Generate AI response based on user input"""
    user_input_lower = user_input.lower()
    
    # Error code responses
    if "p0171" in user_input_lower:
        return "P0171 indicates a lean fuel mixture in Bank 1. Common causes include vacuum leaks, MAF sensor issues, or fuel delivery problems. Check for vacuum leaks first, then inspect the MAF sensor and fuel system."
    
    elif "p0300" in user_input_lower:
        return "P0300 indicates random/multiple cylinder misfires. This could be caused by spark plugs, ignition coils, fuel injectors, or compression issues. Start by checking spark plugs and ignition components."
    
    elif "p0420" in user_input_lower:
        return "P0420 indicates catalytic converter efficiency below threshold. This could be due to a failing catalytic converter, oxygen sensor issues, or exhaust leaks. Check the catalytic converter and oxygen sensors."
    
    elif "p0442" in user_input_lower:
        return "P0442 indicates a small EVAP system leak. Check the gas cap first, then inspect EVAP system hoses and connections for cracks or loose fittings."
    
    # General diagnostic responses
    elif "engine" in user_input_lower and "noise" in user_input_lower:
        return "Engine noise can indicate various issues. Common causes include timing belt problems, bearing wear, or valve train issues. I'd need more specific details about the noise type and when it occurs."
    
    elif "brake" in user_input_lower:
        return "Brake issues can range from simple pad replacement to complex hydraulic problems. What specific brake symptoms are you experiencing? Squealing, grinding, or soft pedal?"
    
    elif "transmission" in user_input_lower:
        return "Transmission problems can be complex. Common issues include fluid leaks, shifting problems, or internal component failure. What transmission symptoms are you seeing?"
    
    elif "electrical" in user_input_lower:
        return "Electrical issues can be tricky to diagnose. Start by checking the battery, alternator, and fuses. What specific electrical problems are you experiencing?"
    
    elif "ac" in user_input_lower or "air conditioning" in user_input_lower:
        return "AC issues often involve refrigerant leaks, compressor problems, or electrical faults. Check refrigerant levels and compressor operation first."
    
    # General help responses
    elif "help" in user_input_lower:
        return "I can help with: Error code diagnosis, repair procedures, parts identification, troubleshooting guides, and technical specifications. What specific issue are you working on?"
    
    elif "diagnostic" in user_input_lower:
        return "For diagnostics, start with a visual inspection, then use OBD-II scanner for codes, and check live data. What symptoms are you seeing?"
    
    else:
        return "I understand you're asking about: " + user_input + ". Could you provide more specific details about the vehicle, symptoms, or error codes you're working with? This will help me give you more targeted advice."

def render_quick_actions():
    """Render quick action buttons for common queries"""
    st.markdown("### Quick Actions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Error Code Lookup"):
            st.session_state.chat_history.append({
                "role": "user", 
                "message": "I need help with error code lookup", 
                "timestamp": datetime.now()
            })
            st.session_state.chat_history.append({
                "role": "bot", 
                "message": "I can help you interpret error codes. Enter the specific code (like P0171) and I'll explain what it means and common causes.", 
                "timestamp": datetime.now()
            })
            st.rerun()
        
        if st.button("🔧 Repair Procedures"):
            st.session_state.chat_history.append({
                "role": "user", 
                "message": "I need repair procedure guidance", 
                "timestamp": datetime.now()
            })
            st.session_state.chat_history.append({
                "role": "bot", 
                "message": "I can guide you through repair procedures. What specific repair are you working on? Include the vehicle make, model, year, and the issue you're addressing.", 
                "timestamp": datetime.now()
            })
            st.rerun()
    
    with col2:
        if st.button("📋 Parts Identification"):
            st.session_state.chat_history.append({
                "role": "user", 
                "message": "I need help identifying parts", 
                "timestamp": datetime.now()
            })
            st.session_state.chat_history.append({
                "role": "bot", 
                "message": "I can help identify parts and components. Describe the part you're looking for, its location on the vehicle, and any markings or numbers you can see.", 
                "timestamp": datetime.now()
            })
            st.rerun()
        
        if st.button("🛠️ Troubleshooting Guide"):
            st.session_state.chat_history.append({
                "role": "user", 
                "message": "I need troubleshooting guidance", 
                "timestamp": datetime.now()
            })
            st.session_state.chat_history.append({
                "role": "bot", 
                "message": "I can help with troubleshooting steps. Describe the symptoms, when they occur, and any error codes you're seeing. I'll guide you through systematic diagnosis.", 
                "timestamp": datetime.now()
            })
            st.rerun()

def clear_chat_history():
    """Clear the chat history"""
    st.session_state.chat_history = [
        {"role": "bot", "message": "Hello! I'm your WrenchAI assistant. How can I help you with your vehicle today?", "timestamp": datetime.now()}
    ]

def export_chat_history():
    """Export chat history for reference"""
    if 'chat_history' in st.session_state and len(st.session_state.chat_history) > 1:
        chat_text = "WrenchAI Chat History\n" + "="*50 + "\n\n"
        
        for chat in st.session_state.chat_history:
            role = "WrenchAI" if chat["role"] == "bot" else "User"
            chat_text += f"{role} ({chat['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}):\n"
            chat_text += f"{chat['message']}\n\n"
        
        return chat_text
    return None
