"""
Enhanced Alzheimer's Prediction System - Main Application

This is the main Streamlit application that provides a unified interface for both
data-based and image-based Alzheimer's detection methods. The application features:

- Enhanced navigation with breadcrumbs and method switching
- Consistent routing between all pages
- Improved error handling and state management
- Configuration-driven UI elements
- Backward compatibility with existing sidebar navigation

Requirements: 1.2, 1.3, 1.4, 6.1, 6.2
"""

import base64
import streamlit as st
from config import *
from streamlit_pages._home_page import home_page
from streamlit_pages._predict_alzheimer import prediction_page
from streamlit_pages._predict_alzheimer_image import prediction_page_image
from streamlit_pages._latest_news import news_page
from streamlit_pages._team_members import team_members
from streamlit_pages._chat_page import chat_bot
from streamlit_pages._navigation_component import NavigationComponent
from streamlit_pages._error_handler import ErrorHandler, model_manager

# SETTING PAGE CONFIG
st.set_page_config(
    page_title="Alzheimer's Prediction Systems",
    page_icon=":brain:",
)

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

def set_page_background(png_file):
    @st.cache_data()
    def get_base64_of_bin_file(bin_file):
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    
    bin_str = get_base64_of_bin_file(png_file)
    page_bg_img = f'''
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{bin_str}");
            }}
        </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

set_page_background(BACKGROUND) 

# STREAMLIT APP
st.sidebar.image(SIDE_BANNER)

st.sidebar.title("Alzheimer's Prediction System")

# Initialize navigation component
nav_component = NavigationComponent()

# Handle navigation state (for programmatic navigation)
navigation_target = nav_component.handle_navigation_state()

# Initialize session state for app mode if not exists
if NAVIGATION_SESSION_KEY not in st.session_state:
    st.session_state[NAVIGATION_SESSION_KEY] = DEFAULT_PAGE

# Update app_mode if navigation target is set
if navigation_target:
    st.session_state[NAVIGATION_SESSION_KEY] = navigation_target

# Sidebar navigation with enhanced options using configuration constants
app_mode = st.sidebar.selectbox(
    "Please navigate through the different sections of our website from here",
    SIDEBAR_OPTIONS,
    index=SIDEBAR_OPTIONS.index(st.session_state[NAVIGATION_SESSION_KEY]) if st.session_state[NAVIGATION_SESSION_KEY] in SIDEBAR_OPTIONS else 0
)

# Update session state when sidebar selection changes
if app_mode != st.session_state[NAVIGATION_SESSION_KEY]:
    st.session_state[NAVIGATION_SESSION_KEY] = app_mode

st.sidebar.write("""
# Disclaimer
The predictions provided by this system are for informational purposes only. Consult a healthcare professional for accurate diagnosis and advice.

# Contact
For inquiries, you can mail us [here](mailto:arpitsengar99@gmail.com).
""")


def route_to_page(page_name: str):
    """
    Route to the appropriate page function based on page name with enhanced error handling.
    
    Args:
        page_name: The name of the page to route to
    """
    page_functions = {
        "Home": home_page,
        "Predict Alzheimer's (Data)": prediction_page,
        "Predict Alzheimer's (Image)": prediction_page_image,
        "ChatBot": chat_bot,
        "Latest News": news_page,
        "Team Members": team_members
    }
    
    page_function = page_functions.get(page_name)
    if page_function:
        try:
            page_function()
            
        except Exception as e:
            ErrorHandler.display_error_message(
                "system",
                f"Failed to load page '{page_name}'",
                f"System error: {str(e)}",
                show_fallback=False
            )
            
            # Provide navigation options
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if st.button("🏠 Return to Home", type="primary", use_container_width=True):
                    st.session_state[NAVIGATION_SESSION_KEY] = DEFAULT_PAGE
                    st.rerun()
    else:
        ErrorHandler.display_error_message(
            "system",
            f"Page '{page_name}' not found",
            "The requested page does not exist",
            show_fallback=False
        )
        
        # Auto-redirect to home after showing error
        st.session_state[NAVIGATION_SESSION_KEY] = DEFAULT_PAGE
        st.rerun()


def initialize_navigation_state():
    """Initialize navigation-related session state variables."""
    # Initialize app mode if not exists
    if NAVIGATION_SESSION_KEY not in st.session_state:
        st.session_state[NAVIGATION_SESSION_KEY] = DEFAULT_PAGE
    
    # Initialize navigation target if not exists
    if NAVIGATION_TARGET_KEY not in st.session_state:
        st.session_state[NAVIGATION_TARGET_KEY] = None
    
    # Initialize method selection state if not exists
    if "selected_method" not in st.session_state:
        st.session_state.selected_method = None
    
    # Initialize prediction results state if not exists
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None


def handle_navigation_routing():
    """Handle navigation routing and state management."""
    # Handle programmatic navigation
    navigation_target = nav_component.handle_navigation_state()
    
    # Update app_mode if navigation target is set
    if navigation_target:
        st.session_state[NAVIGATION_SESSION_KEY] = navigation_target
    
    # Get current mode from session state
    current_mode = st.session_state[NAVIGATION_SESSION_KEY]
    
    # Validate current mode is in allowed options
    if current_mode not in SIDEBAR_OPTIONS:
        st.session_state[NAVIGATION_SESSION_KEY] = DEFAULT_PAGE
        current_mode = DEFAULT_PAGE
    
    return current_mode





@st.cache_resource
def initialize_models():
    """Initialize both prediction models at application startup."""
    # Load data-based model
    data_model_path = 'model/alzheimer_model.pkl'
    model_manager.load_data_model(data_model_path)
    
    # Load image-based model
    image_model_path = 'Image_based_Alzehimer/Alzheimer_Detection-main/Src/alzheimer_efficientnet_model.pth'
    model_manager.load_image_model(image_model_path)
    
    return model_manager


def main():
    """Main application function with enhanced routing and navigation."""
    # Initialize models at startup
    initialize_models()
    
    # Initialize navigation state
    initialize_navigation_state()
    
    # Inject navigation CSS
    st.markdown(nav_component.get_navigation_css(), unsafe_allow_html=True)
    
    # Handle navigation routing
    current_mode = handle_navigation_routing()
    
    # Route to appropriate page based on current app_mode
    final_mode = st.session_state[NAVIGATION_SESSION_KEY]
    
    try:
        route_to_page(final_mode)
    except Exception as e:
        st.error(f"An error occurred while loading the page: {str(e)}")
        st.info("Redirecting to home page...")
        st.session_state[NAVIGATION_SESSION_KEY] = DEFAULT_PAGE
        st.rerun()


if __name__ == "__main__":
    main()