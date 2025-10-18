import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import json
import uuid
from datetime import datetime
import os
from pathlib import Path

# Import custom components
from components.sidebar import render_sidebar, handle_sidebar_actions
from components.vehicle_database import render_vehicle_database, render_vehicle_details
from components.chat_interface import render_chat_widget, render_chat_interface, render_quick_actions
from components.obd_tools import render_obd_tools

# Page configuration
st.set_page_config(
    page_title="WrenchAI - Intelligent Mechanic Assistant",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import custom CSS
def load_css():
    with open("styles.css", "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'current_user' not in st.session_state:
    st.session_state.current_user = None
if 'chat_open' not in st.session_state:
    st.session_state.chat_open = False
if 'selected_vehicle' not in st.session_state:
    st.session_state.selected_vehicle = None
if 'discussion_data' not in st.session_state:
    st.session_state.discussion_data = {
        'posts': [],
        'comments': {},
        'votes': {}
    }

# Load CSS
load_css()

# Vehicle database
VEHICLE_DATABASE = {
    "Toyota": {
        "logo": "🚗",
        "models": [
            {"name": "Camry 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Corolla 2023", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "RAV4 2021", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Prius 2022", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Highlander 2023", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Honda": {
        "logo": "🏍",
        "models": [
            {"name": "Civic 2023", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Accord 2022", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "CR-V 2021", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Pilot 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Fit 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Ford": {
        "logo": "🚙",
        "models": [
            {"name": "F-150 2021", "image": "🚛", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Mustang 2023", "image": "🏎", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Explorer 2022", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Escape 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Focus 2021", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "BMW": {
        "logo": "⚫️",
        "models": [
            {"name": "3 Series 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "X5 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "5 Series 2021", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "X3 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "i3 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Mercedes": {
        "logo": "🟦",
        "models": [
            {"name": "C-Class 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "E-Class 2023", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "GLC 2021", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "S-Class 2023", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "A-Class 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Hyundai": {
        "logo": "🟥",
        "models": [
            {"name": "Elantra 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Sonata 2023", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Tucson 2021", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Santa Fe 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Kona 2022", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Nissan": {
        "logo": "🚗",
        "models": [
            {"name": "Altima 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Sentra 2023", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Rogue 2021", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Pathfinder 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Versa 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Chevrolet": {
        "logo": "🚗",
        "models": [
            {"name": "Silverado 2021", "image": "🚛", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Malibu 2023", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Equinox 2022", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Traverse 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Cruze 2021", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Volkswagen": {
        "logo": "🚗",
        "models": [
            {"name": "Jetta 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Passat 2023", "image": "🚗", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Tiguan 2021", "image": "🚙", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Atlas 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "Golf 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    },
    "Audi": {
        "logo": "🚗",
        "models": [
            {"name": "A4 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Q5 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "A6 2021", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]},
            {"name": "Q7 2023", "image": "🚙", "common_issues": ["P0420", "P0442", "Electrical", "AC Issue"]},
            {"name": "A3 2022", "image": "🚗", "common_issues": ["P0171", "P0300", "Brake Noise", "Transmission Shudder"]}
        ]
    }
}

# Common issues data
COMMON_ISSUES = {
    "P0171": {"name": "Lean Code", "icon": "🔧", "description": "System Too Lean Bank 1"},
    "P0300": {"name": "Misfire", "icon": "⚡", "description": "Random/Multiple Cylinder Misfire"},
    "Brake": {"name": "Brake Noise", "icon": "🛑", "description": "Brake System Noise"},
    "Trans": {"name": "Transmission Shudder", "icon": "⚙️", "description": "Transmission Shudder"},
    "P0420": {"name": "Cat Efficiency", "icon": "💨", "description": "Catalyst System Efficiency Below Threshold"},
    "P0442": {"name": "EVAP Leak", "icon": "⛽", "description": "Evaporative Emission System Leak"},
    "Electrical": {"name": "Electrical", "icon": "🔋", "description": "Electrical System Issue"},
    "AC Issue": {"name": "AC Issue", "icon": "❄️", "description": "Air Conditioning Problem"}
}

def render_sidebar():
    """Render the sidebar with quick actions and OBD-II tools"""
    st.sidebar.markdown("## 🔧 QUICK ACTIONS")
    
    col1, col2 = st.sidebar.columns(2)
    
    with col1:
        if st.button("🔍 Search Issue/Code", key="search_btn", use_container_width=True):
            st.session_state.action = "search"
        if st.button("📁 Upload Photo/PDF", key="upload_btn", use_container_width=True):
            st.session_state.action = "upload"
    
    with col2:
        if st.button("🎤 Voice Query", key="voice_btn", use_container_width=True):
            st.session_state.action = "voice"
        if st.button("🚗 Vehicle Lookup", key="vehicle_btn", use_container_width=True):
            st.session_state.action = "vehicle"
    
    st.sidebar.markdown("## 🔧 OBD-II TOOLS")
    
    if st.sidebar.button("🔧 Scan All Codes", key="scan_btn", use_container_width=True):
        st.session_state.action = "scan"
    
    if st.sidebar.button("📋 Code Database", key="code_db_btn", use_container_width=True):
        st.session_state.action = "code_db"
    
    if st.sidebar.button("📊 Live Data Monitor", key="monitor_btn", use_container_width=True):
        st.session_state.action = "monitor"
    
    if st.sidebar.button("🔄 Reset/Clear Codes", key="reset_btn", use_container_width=True):
        st.session_state.action = "reset"

def render_vehicle_database():
    """Render the vehicle database section"""
    st.markdown("## 🚗 VEHICLE DATABASE")
    
    # Manufacturer grid
    st.markdown("### Manufacturers")
    manufacturers = list(VEHICLE_DATABASE.keys())
    
    # Create 2 rows of 3 columns
    for row in range(0, len(manufacturers), 3):
        cols = st.columns(3)
        for i, col in enumerate(cols):
            if row + i < len(manufacturers):
                manufacturer = manufacturers[row + i]
                with col:
                    if st.button(f"{VEHICLE_DATABASE[manufacturer]['logo']} {manufacturer}", 
                               key=f"mfg_{manufacturer}", use_container_width=True):
                        st.session_state.selected_manufacturer = manufacturer
    
    # Popular models section
    st.markdown("### Popular Models")
    if 'selected_manufacturer' in st.session_state:
        manufacturer = st.session_state.selected_manufacturer
        models = VEHICLE_DATABASE[manufacturer]['models']
        
        cols = st.columns(3)
        for i, model in enumerate(models[:3]):
            with cols[i]:
                with st.container():
                    st.markdown(f"""
                    <div class="model-card">
                        <h4>{model['image']} {model['name']}</h4>
                        <p>Common Issues: {', '.join(model['common_issues'][:2])}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button(f"View Details", key=f"model_{i}"):
                        st.session_state.selected_vehicle = model
                        st.session_state.show_discussion = True

def render_common_issues():
    """Render the common issues section"""
    st.markdown("## 🔧 TODAY'S COMMON ISSUES")
    
    issues = list(COMMON_ISSUES.items())
    
    # First row
    cols = st.columns(4)
    for i, (code, issue) in enumerate(issues[:4]):
        with cols[i]:
            with st.container():
                st.markdown(f"""
                <div class="issue-card">
                    <h4>{issue['icon']} [{code}] {issue['name']}</h4>
                    <p>{issue['description']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"View Solution", key=f"issue_{code}"):
                    st.session_state.selected_issue = code
    
    # Second row
    cols = st.columns(4)
    for i, (code, issue) in enumerate(issues[4:]):
        with cols[i]:
            with st.container():
                st.markdown(f"""
                <div class="issue-card">
                    <h4>{issue['icon']} [{code}] {issue['name']}</h4>
                    <p>{issue['description']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"View Solution", key=f"issue_{code}"):
                    st.session_state.selected_issue = code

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

def render_authentication():
    """Render authentication forms"""
    if not st.session_state.authenticated:
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.markdown("""
            <div class="auth-container">
                <h2>🔧 WrenchAI Login</h2>
                <h3>Login to Your Account</h3>
            </div>
            """, unsafe_allow_html=True)
            
            with st.form("login_form"):
                email = st.text_input("📧 Email", placeholder="Enter your email")
                password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
                remember = st.checkbox("Remember me")
                
                col1, col2 = st.columns(2)
                with col1:
                    login_clicked = st.form_submit_button("Login", use_container_width=True)
                with col2:
                    signup_clicked = st.form_submit_button("Create Account", use_container_width=True)
                
                if login_clicked:
                    if email and password:
                        st.session_state.authenticated = True
                        st.session_state.current_user = {"email": email, "name": "Mechanic User"}
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Please fill in all fields")
                
                if signup_clicked:
                    st.session_state.show_signup = True
                    st.rerun()
            
            # Social login buttons
            st.markdown("""
            <div class="social-login">
                <button class="google-btn">🔍 Login with Google</button>
                <button class="facebook-btn">📘 Login with Facebook</button>
            </div>
            """, unsafe_allow_html=True)
    
    elif 'show_signup' in st.session_state and st.session_state.show_signup:
        render_signup_form()

def render_signup_form():
    """Render the signup form"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="auth-container">
            <h2>Create Account</h2>
        </div>
        """, unsafe_allow_html=True)
        
        with st.form("signup_form"):
            full_name = st.text_input("👤 Full Name", placeholder="Enter your full name")
            email = st.text_input("📧 Email", placeholder="Enter your email")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
            confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Confirm your password")
            
            specialization = st.selectbox("Company/Specialization", [
                "Toyota Specialist", "Honda Expert", "BMW Certified", 
                "General Mechanic", "Electrical Specialist", "Transmission Expert"
            ])
            
            experience = st.selectbox("Experience Level", [
                "Apprentice (0-2 years)", "Journeyman (2-5 years)", 
                "Master Mechanic (5+ years)", "Shop Owner"
            ])
            
            terms = st.checkbox("I agree to Terms & Conditions")
            
            col1, col2 = st.columns(2)
            with col1:
                create_clicked = st.form_submit_button("Create Account", use_container_width=True)
            with col2:
                back_clicked = st.form_submit_button("Back to Login", use_container_width=True)
            
            if create_clicked:
                if all([full_name, email, password, confirm_password]) and terms:
                    if password == confirm_password:
                        st.session_state.authenticated = True
                        st.session_state.current_user = {
                            "name": full_name, "email": email, 
                            "specialization": specialization, "experience": experience
                        }
                        st.session_state.show_signup = False
                        st.success("Account created successfully!")
                        st.rerun()
                    else:
                        st.error("Passwords do not match")
                else:
                    st.error("Please fill in all fields and accept terms")
            
            if back_clicked:
                st.session_state.show_signup = False
                st.rerun()

def render_discussion_page():
    """Render the discussion page with Reddit-style interactions"""
    if 'show_discussion' in st.session_state and st.session_state.show_discussion:
        st.markdown("## 💬 Discussion Forum")
        
        # Discussion tabs
        tab1, tab2, tab3, tab4 = st.tabs(["Problems & Troubleshooting", "General", "Common Issues", "Technical Support"])
        
        with tab1:
            st.markdown("### 🔧 Problems & Troubleshooting")
            
            # Create new post
            with st.expander("Create New Post"):
                with st.form("new_post"):
                    title = st.text_input("Post Title")
                    content = st.text_area("Post Content")
                    category = st.selectbox("Category", ["Engine Issues", "Transmission", "Electrical", "Brakes", "Other"])
                    
                    if st.form_submit_button("Post"):
                        if title and content:
                            post_id = str(uuid.uuid4())
                            new_post = {
                                "id": post_id,
                                "title": title,
                                "content": content,
                                "category": category,
                                "author": st.session_state.current_user["name"],
                                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
                                "votes": 0,
                                "comments": []
                            }
                            st.session_state.discussion_data['posts'].append(new_post)
                            st.success("Post created successfully!")
                            st.rerun()
            
            # Display posts
            for post in st.session_state.discussion_data['posts']:
                with st.container():
                    st.markdown(f"""
                    <div class="post-card">
                        <h4>{post['title']}</h4>
                        <p><strong>By:</strong> {post['author']} | <strong>Category:</strong> {post['category']} | <strong>Time:</strong> {post['timestamp']}</p>
                        <p>{post['content']}</p>
                        <div class="post-actions">
                            <span>👍 {post['votes']} votes</span>
                            <span>💬 {len(post['comments'])} comments</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    col1, col2, col3 = st.columns([1, 1, 2])
                    with col1:
                        if st.button(f"👍 Upvote", key=f"upvote_{post['id']}"):
                            post['votes'] += 1
                            st.rerun()
                    with col2:
                        if st.button(f"👎 Downvote", key=f"downvote_{post['id']}"):
                            post['votes'] -= 1
                            st.rerun()
                    with col3:
                        if st.button(f"💬 Comment", key=f"comment_{post['id']}"):
                            st.session_state.selected_post = post['id']
        
        with tab2:
            st.markdown("### 💬 General Discussion")
            st.info("General discussion about automotive topics, tools, and techniques.")
        
        with tab3:
            st.markdown("### 🔧 Common Issues")
            st.info("Discuss common vehicle issues and their solutions.")
        
        with tab4:
            st.markdown("### 🛠️ Technical Support")
            st.info("Get help with technical questions and advanced diagnostics.")

def main():
    """Main application function"""
    # Authentication check
    if not st.session_state.authenticated:
        render_authentication()
        return
    
    # Handle sidebar actions
    handle_sidebar_actions()
    
    # Main layout
    col1, col2 = st.columns([1, 3])
    
    with col1:
        render_sidebar()
    
    with col2:
        if 'show_discussion' in st.session_state and st.session_state.show_discussion:
            render_discussion_page()
        elif 'action' in st.session_state and st.session_state.action == "chat":
            render_chat_interface()
        elif 'action' in st.session_state and st.session_state.action in ["scan", "code_db", "monitor", "reset"]:
            render_obd_tools()
        else:
            render_vehicle_database()
            st.markdown("---")
            render_common_issues()
    
    # Floating chat widget
    render_chat_widget()
    
    # JavaScript for chat functionality
    st.markdown("""
    <script>
    function toggleChat() {
        // Toggle chat widget
        console.log('Toggle chat');
    }
    </script>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
