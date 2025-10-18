"""
Demo script for WrenchAI - Intelligent Mechanic Assistant
This script demonstrates the key features of the application
"""

import streamlit as st
import pandas as pd
from datetime import datetime

def run_demo():
    """Run a demonstration of WrenchAI features"""
    st.title("🔧 WrenchAI Demo")
    st.markdown("Welcome to the WrenchAI Intelligent Mechanic Assistant Demo!")
    
    # Demo sections
    st.markdown("## 🚗 Vehicle Database Demo")
    
    # Sample vehicle data
    vehicles = pd.DataFrame({
        'Manufacturer': ['Toyota', 'Honda', 'Ford', 'BMW', 'Mercedes'],
        'Model': ['Camry 2022', 'Civic 2023', 'F-150 2021', '3 Series 2022', 'C-Class 2022'],
        'Common Issues': [
            'P0171, P0300, Brake Noise',
            'P0420, P0442, Electrical',
            'P0171, P0300, Transmission',
            'P0171, P0300, Brake Noise',
            'P0420, P0442, Electrical'
        ]
    })
    
    st.dataframe(vehicles, use_container_width=True)
    
    # OBD-II Codes Demo
    st.markdown("## 🔧 OBD-II Codes Demo")
    
    codes = pd.DataFrame({
        'Code': ['P0171', 'P0300', 'P0420', 'P0442'],
        'Description': [
            'System Too Lean Bank 1',
            'Random/Multiple Cylinder Misfire',
            'Catalyst System Efficiency Below Threshold',
            'Evaporative Emission System Leak'
        ],
        'Severity': ['Medium', 'High', 'Medium', 'Low']
    })
    
    st.dataframe(codes, use_container_width=True)
    
    # Chat Demo
    st.markdown("## 💬 AI Assistant Demo")
    
    if st.button("Ask AI Assistant"):
        st.success("AI Response: I can help you diagnose P0171 - System Too Lean Bank 1. Common causes include vacuum leaks, MAF sensor issues, or fuel delivery problems.")
    
    # Discussion Forum Demo
    st.markdown("## 💬 Discussion Forum Demo")
    
    posts = pd.DataFrame({
        'Title': ['P0171 on Toyota Camry', 'Brake noise diagnosis', 'Transmission shudder'],
        'Author': ['Mechanic_John', 'Tech_Sarah', 'Expert_Mike'],
        'Votes': [15, 8, 12],
        'Comments': [5, 3, 7]
    })
    
    st.dataframe(posts, use_container_width=True)
    
    st.markdown("## 🎯 Key Features Demonstrated:")
    st.markdown("""
    ✅ **Vehicle Database** - Browse manufacturers and models
    ✅ **OBD-II Tools** - Diagnostic code scanning and analysis
    ✅ **AI Chat Assistant** - Intelligent troubleshooting help
    ✅ **Discussion Forum** - Community knowledge sharing
    ✅ **Authentication** - Secure user management
    ✅ **Responsive Design** - Mobile and tablet optimized
    """)

if __name__ == "__main__":
    run_demo()
