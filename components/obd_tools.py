"""
OBD-II Tools component for WrenchAI - Diagnostic tools and code management
"""

import streamlit as st
import pandas as pd
import random
from datetime import datetime

# OBD-II Error Code Database
OBD_CODES = {
    "P0171": {
        "description": "System Too Lean Bank 1",
        "category": "Fuel System",
        "severity": "Medium",
        "common_causes": ["Vacuum leak", "MAF sensor", "Fuel filter", "O2 sensor"],
        "solutions": ["Check for vacuum leaks", "Clean/replace MAF sensor", "Replace fuel filter", "Test O2 sensor"]
    },
    "P0300": {
        "description": "Random/Multiple Cylinder Misfire",
        "category": "Ignition System",
        "severity": "High",
        "common_causes": ["Spark plugs", "Ignition coils", "Fuel injectors", "Compression"],
        "solutions": ["Replace spark plugs", "Test ignition coils", "Clean fuel injectors", "Compression test"]
    },
    "P0420": {
        "description": "Catalyst System Efficiency Below Threshold",
        "category": "Emission System",
        "severity": "Medium",
        "common_causes": ["Catalytic converter", "O2 sensor", "Exhaust leak"],
        "solutions": ["Replace catalytic converter", "Test O2 sensors", "Check exhaust system"]
    },
    "P0442": {
        "description": "Evaporative Emission System Leak",
        "category": "Emission System",
        "severity": "Low",
        "common_causes": ["Gas cap", "EVAP hoses", "Purge valve"],
        "solutions": ["Tighten/replace gas cap", "Inspect EVAP hoses", "Test purge valve"]
    },
    "P0128": {
        "description": "Coolant Thermostat Below Regulating Temperature",
        "category": "Cooling System",
        "severity": "Medium",
        "common_causes": ["Thermostat", "Coolant temperature sensor", "Cooling system"],
        "solutions": ["Replace thermostat", "Test coolant sensor", "Flush cooling system"]
    },
    "P0505": {
        "description": "Idle Control System Malfunction",
        "category": "Engine Control",
        "severity": "Medium",
        "common_causes": ["Idle air control valve", "Throttle body", "Vacuum leak"],
        "solutions": ["Clean IAC valve", "Clean throttle body", "Check for vacuum leaks"]
    }
}

def render_obd_tools():
    """Render the main OBD-II tools interface"""
    st.markdown("## 🔧 OBD-II Diagnostic Tools")
    
    # Tool selection
    tool_option = st.selectbox(
        "Select OBD-II Tool",
        ["Code Scanner", "Code Database", "Live Data Monitor", "Code Reset"]
    )
    
    if tool_option == "Code Scanner":
        render_code_scanner()
    elif tool_option == "Code Database":
        render_code_database()
    elif tool_option == "Live Data Monitor":
        render_live_monitor()
    elif tool_option == "Code Reset":
        render_code_reset()

def render_code_scanner():
    """Render OBD-II code scanner interface"""
    st.markdown("### 🔧 OBD-II Code Scanner")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("**Connection Status:**")
        if st.button("Connect to Vehicle"):
            st.success("✅ Connected to vehicle OBD-II port")
            st.session_state.obd_connected = True
        
        if st.session_state.get('obd_connected', False):
            st.markdown("**Available Protocols:**")
            protocols = ["ISO 9141-2", "ISO 14230-4 (KWP2000)", "ISO 15765-4 (CAN)"]
            for protocol in protocols:
                st.info(f"• {protocol}")
    
    with col2:
        st.markdown("**Scan Options:**")
        
        if st.button("🔍 Quick Scan", use_container_width=True):
            if st.session_state.get('obd_connected', False):
                perform_quick_scan()
            else:
                st.warning("Please connect to vehicle first")
        
        if st.button("🔬 Full Scan", use_container_width=True):
            if st.session_state.get('obd_connected', False):
                perform_full_scan()
            else:
                st.warning("Please connect to vehicle first")
        
        if st.button("🔄 Clear Codes", use_container_width=True):
            if st.session_state.get('obd_connected', False):
                clear_all_codes()
            else:
                st.warning("Please connect to vehicle first")

def perform_quick_scan():
    """Simulate a quick OBD-II scan"""
    st.markdown("### 🔍 Quick Scan Results")
    
    # Simulate random codes
    detected_codes = random.sample(list(OBD_CODES.keys()), random.randint(1, 3))
    
    st.success(f"Scan completed! Found {len(detected_codes)} error code(s)")
    
    for code in detected_codes:
        code_info = OBD_CODES[code]
        
        with st.expander(f"❌ {code} - {code_info['description']}"):
            st.markdown(f"**Category:** {code_info['category']}")
            st.markdown(f"**Severity:** {code_info['severity']}")
            
            st.markdown("**Common Causes:**")
            for cause in code_info['common_causes']:
                st.markdown(f"• {cause}")
            
            st.markdown("**Recommended Solutions:**")
            for solution in code_info['solutions']:
                st.markdown(f"• {solution}")

def perform_full_scan():
    """Simulate a comprehensive OBD-II scan"""
    st.markdown("### 🔬 Full Scan Results")
    
    # Simulate more comprehensive scan
    all_codes = list(OBD_CODES.keys())
    detected_codes = random.sample(all_codes, random.randint(2, 5))
    
    st.success(f"Full scan completed! Found {len(detected_codes)} error code(s)")
    
    # Create a summary table
    scan_data = []
    for code in detected_codes:
        code_info = OBD_CODES[code]
        scan_data.append({
            "Code": code,
            "Description": code_info['description'],
            "Category": code_info['category'],
            "Severity": code_info['severity']
        })
    
    df = pd.DataFrame(scan_data)
    st.dataframe(df, use_container_width=True)
    
    # Detailed analysis
    st.markdown("### 📊 Scan Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Codes", len(detected_codes))
    
    with col2:
        high_severity = sum(1 for code in detected_codes if OBD_CODES[code]['severity'] == 'High')
        st.metric("High Severity", high_severity)
    
    with col3:
        categories = set(OBD_CODES[code]['category'] for code in detected_codes)
        st.metric("Affected Systems", len(categories))

def render_code_database():
    """Render OBD-II code database interface"""
    st.markdown("### 📋 OBD-II Code Database")
    
    # Search functionality
    search_code = st.text_input("Search Error Code", placeholder="P0171")
    
    if search_code.upper() in OBD_CODES:
        code_info = OBD_CODES[search_code.upper()]
        
        st.success(f"Found: {search_code.upper()}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"**Description:** {code_info['description']}")
            st.markdown(f"**Category:** {code_info['category']}")
            st.markdown(f"**Severity:** {code_info['severity']}")
        
        with col2:
            st.markdown("**Common Causes:**")
            for cause in code_info['common_causes']:
                st.markdown(f"• {cause}")
        
        st.markdown("**Recommended Solutions:**")
        for solution in code_info['solutions']:
            st.markdown(f"• {solution}")
    
    elif search_code:
        st.warning(f"Code {search_code} not found in database")
    
    # Browse all codes
    st.markdown("### Browse All Codes")
    
    # Filter options
    col1, col2 = st.columns(2)
    
    with col1:
        category_filter = st.selectbox("Filter by Category", ["All"] + list(set(code['category'] for code in OBD_CODES.values())))
    
    with col2:
        severity_filter = st.selectbox("Filter by Severity", ["All"] + list(set(code['severity'] for code in OBD_CODES.values())))
    
    # Display filtered codes
    filtered_codes = []
    for code, info in OBD_CODES.items():
        if (category_filter == "All" or info['category'] == category_filter) and \
           (severity_filter == "All" or info['severity'] == severity_filter):
            filtered_codes.append((code, info))
    
    for code, info in filtered_codes:
        with st.expander(f"{code} - {info['description']}"):
            st.markdown(f"**Category:** {info['category']} | **Severity:** {info['severity']}")
            
            st.markdown("**Common Causes:**")
            for cause in info['common_causes']:
                st.markdown(f"• {cause}")
            
            st.markdown("**Solutions:**")
            for solution in info['solutions']:
                st.markdown(f"• {solution}")

def render_live_monitor():
    """Render live data monitor interface"""
    st.markdown("### 📊 Live Data Monitor")
    
    if not st.session_state.get('obd_connected', False):
        st.warning("Please connect to vehicle first to view live data")
        return
    
    # Simulate live data
    st.markdown("**Real-time Vehicle Data:**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Engine RPM", f"{random.randint(800, 3000)}", "0")
        st.metric("Throttle Position", f"{random.randint(0, 100)}%", "0%")
        st.metric("Engine Load", f"{random.randint(10, 90)}%", "0%")
    
    with col2:
        st.metric("Coolant Temp", f"{random.randint(80, 95)}°C", "0°C")
        st.metric("Intake Air Temp", f"{random.randint(15, 35)}°C", "0°C")
        st.metric("Fuel Level", f"{random.randint(20, 100)}%", "0%")
    
    with col3:
        st.metric("Battery Voltage", f"{random.uniform(12.0, 14.5):.1f}V", "0V")
        st.metric("O2 Sensor 1", f"{random.uniform(0.1, 1.0):.2f}V", "0V")
        st.metric("Fuel Trim", f"{random.randint(-10, 10)}%", "0%")
    
    # Data logging
    if st.button("📊 Start Data Logging"):
        st.success("Data logging started! Recording vehicle parameters...")
        st.info("Data will be saved for analysis and troubleshooting")
    
    if st.button("⏹️ Stop Data Logging"):
        st.info("Data logging stopped. Log saved successfully!")

def render_code_reset():
    """Render code reset interface"""
    st.markdown("### 🔄 Code Reset & Clear")
    
    if not st.session_state.get('obd_connected', False):
        st.warning("Please connect to vehicle first to clear codes")
        return
    
    st.markdown("**⚠️ Warning:** Clearing codes will reset the vehicle's diagnostic memory.")
    st.markdown("**Note:** Only clear codes after addressing the underlying issues.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔄 Clear All Codes", type="primary", use_container_width=True):
            st.success("All diagnostic codes cleared successfully!")
            st.info("Monitor the vehicle for any recurring issues")
    
    with col2:
        specific_code = st.text_input("Clear Specific Code", placeholder="P0171")
        if st.button("Clear Specific Code", use_container_width=True):
            if specific_code:
                st.success(f"Code {specific_code} cleared successfully!")
            else:
                st.warning("Please enter a code to clear")
    
    # Reset confirmation
    st.markdown("### Reset Confirmation")
    
    if st.checkbox("I understand the implications of clearing codes"):
        if st.button("Confirm Reset", type="primary"):
            st.success("✅ Reset confirmed and executed!")
            st.info("Vehicle diagnostic memory has been cleared")

def clear_all_codes():
    """Clear all diagnostic codes"""
    st.success("All diagnostic codes cleared successfully!")
    st.info("Monitor the vehicle for any recurring issues")
    
    # Reset connection status
    st.session_state.obd_connected = False

def get_code_info(code):
    """Get detailed information about a specific OBD code"""
    return OBD_CODES.get(code.upper(), None)

def search_codes_by_category(category):
    """Search codes by category"""
    return {code: info for code, info in OBD_CODES.items() if info['category'] == category}

def get_severity_stats():
    """Get statistics about code severity"""
    severity_counts = {}
    for info in OBD_CODES.values():
        severity = info['severity']
        severity_counts[severity] = severity_counts.get(severity, 0) + 1
    return severity_counts
