"""
Vehicle Database component for WrenchAI - Manufacturer grid and model cards
"""

import streamlit as st

# Vehicle database with 10 companies and 5 models each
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

def render_vehicle_database():
    """Render the vehicle database section with manufacturer grid and model cards"""
    st.markdown("## 🚗 VEHICLE DATABASE")
    
    # Manufacturer grid
    st.markdown("### Manufacturers")
    manufacturers = list(VEHICLE_DATABASE.keys())
    
    # Create 2 rows of 3 columns for manufacturers
    for row in range(0, len(manufacturers), 3):
        cols = st.columns(3)
        for i, col in enumerate(cols):
            if row + i < len(manufacturers):
                manufacturer = manufacturers[row + i]
                with col:
                    if st.button(f"{VEHICLE_DATABASE[manufacturer]['logo']} {manufacturer}", 
                               key=f"mfg_{manufacturer}", use_container_width=True):
                        st.session_state.selected_manufacturer = manufacturer
                        st.success(f"Selected {manufacturer} - Browse models below")
    
    # Popular models section
    st.markdown("### Popular Models")
    
    if 'selected_manufacturer' in st.session_state:
        manufacturer = st.session_state.selected_manufacturer
        models = VEHICLE_DATABASE[manufacturer]['models']
        
        st.markdown(f"**{manufacturer} Models:**")
        
        # Display models in 3 columns
        cols = st.columns(3)
        for i, model in enumerate(models):
            col_idx = i % 3
            with cols[col_idx]:
                with st.container():
                    st.markdown(f"""
                    <div class="model-card">
                        <h4>{model['image']} {model['name']}</h4>
                        <p><strong>Common Issues:</strong> {', '.join(model['common_issues'][:2])}</p>
                        <p><strong>Total Issues:</strong> {len(model['common_issues'])}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button(f"View Details", key=f"model_{manufacturer}_{i}"):
                        st.session_state.selected_vehicle = model
                        st.session_state.show_discussion = True
                        st.success(f"Selected {model['name']} - Opening discussion forum")
    else:
        # Show popular models from all manufacturers
        st.info("Select a manufacturer above to view their models, or browse popular models below:")
        
        # Display popular models from different manufacturers
        popular_models = [
            ("Toyota", "Camry 2022"),
            ("Honda", "Civic 2023"), 
            ("Ford", "F-150 2021")
        ]
        
        cols = st.columns(3)
        for i, (mfg, model_name) in enumerate(popular_models):
            with cols[i]:
                model_data = VEHICLE_DATABASE[mfg]['models'][0]  # Get first model as example
                with st.container():
                    st.markdown(f"""
                    <div class="model-card">
                        <h4>{model_data['image']} {model_name}</h4>
                        <p><strong>Manufacturer:</strong> {mfg}</p>
                        <p><strong>Common Issues:</strong> {', '.join(model_data['common_issues'][:2])}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button(f"View {model_name}", key=f"popular_{i}"):
                        st.session_state.selected_vehicle = model_data
                        st.session_state.show_discussion = True
                        st.success(f"Selected {model_name} - Opening discussion forum")

def render_vehicle_details():
    """Render detailed vehicle information when a model is selected"""
    if 'selected_vehicle' in st.session_state and st.session_state.selected_vehicle:
        vehicle = st.session_state.selected_vehicle
        
        st.markdown("### 🚗 Vehicle Details")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"""
            **Vehicle:** {vehicle['name']}
            
            **Common Issues:**
            """)
            
            for issue in vehicle['common_issues']:
                st.markdown(f"• {issue}")
        
        with col2:
            st.markdown(f"""
            **Image:** {vehicle['image']}
            
            **Status:** Available for Discussion
            """)
        
        # Action buttons
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("💬 Join Discussion"):
                st.session_state.show_discussion = True
                st.rerun()
        
        with col2:
            if st.button("🔧 View Solutions"):
                st.info("Solutions and troubleshooting guides would be displayed here")
        
        with col3:
            if st.button("📊 View Statistics"):
                st.info("Vehicle statistics and common problems would be displayed here")

def get_vehicle_models(manufacturer):
    """Get all models for a specific manufacturer"""
    if manufacturer in VEHICLE_DATABASE:
        return VEHICLE_DATABASE[manufacturer]['models']
    return []

def get_common_issues_for_model(manufacturer, model_name):
    """Get common issues for a specific model"""
    models = get_vehicle_models(manufacturer)
    for model in models:
        if model['name'] == model_name:
            return model['common_issues']
    return []

def search_vehicles(query):
    """Search for vehicles by name or manufacturer"""
    results = []
    query = query.lower()
    
    for manufacturer, data in VEHICLE_DATABASE.items():
        if query in manufacturer.lower():
            results.extend([(manufacturer, model) for model in data['models']]) for model in data['models']
        else:
            for model in data['models']:
                if query in model['name'].lower():
                    results.append((manufacturer, model))
    
    return results
