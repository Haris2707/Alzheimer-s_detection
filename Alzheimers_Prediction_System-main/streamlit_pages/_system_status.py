"""
System Status Display Module for Alzheimer's Prediction System

This module provides functions to display system status and method availability
badges for the unified Alzheimer's detection application.

Requirements: 1.1, 5.1, 5.2
"""

import streamlit as st
from ._error_handler import model_manager


def get_method_availability_badge(method_type: str) -> str:
    """
    Generate an availability badge for a detection method.

    Args:
        method_type: Type of method ('data' or 'image')

    Returns:
        HTML string for the availability badge
    """
    is_available = model_manager.is_model_available(method_type)

    if is_available:
        return '<span style="color: #4CAF50; font-weight: bold;">✅ Available</span>'
    else:
        return '<span style="color: #f44336; font-weight: bold;">❌ Unavailable</span>'


def display_system_status():
    """
    Display the current system status including model availability.

    Shows which detection methods are currently available and provides
    guidance for unavailable methods.
    """
    st.markdown("### 🔍 System Status")

    # Check model availability
    data_available = model_manager.is_model_available("data")
    image_available = model_manager.is_model_available("image")

    # Display status in columns
    col1, col2 = st.columns(2)

    with col1:
        status_icon = "✅" if data_available else "❌"
        status_color = "#4CAF50" if data_available else "#f44336"
        st.markdown(f"""
        <div style="padding: 10px; border-radius: 5px; border: 1px solid {status_color}; background-color: rgba(76, 175, 80, 0.1);">
            <h4 style="color: {status_color}; margin: 0;">{status_icon} Data-Based Detection</h4>
            <p style="margin: 5px 0; color: #ffffff;">Clinical & demographic data analysis</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        status_icon = "✅" if image_available else "❌"
        status_color = "#4CAF50" if image_available else "#f44336"
        st.markdown(f"""
        <div style="padding: 10px; border-radius: 5px; border: 1px solid {status_color}; background-color: rgba(76, 175, 80, 0.1);">
            <h4 style="color: {status_color}; margin: 0;">{status_icon} Image-Based Detection</h4>
            <p style="margin: 5px 0; color: #ffffff;">Brain MRI scan analysis</p>
        </div>
        """, unsafe_allow_html=True)

    # Overall system status
    if data_available and image_available:
        st.success("🎉 **All detection methods are available!** You can use both data-based and image-based detection.")
    elif data_available or image_available:
        available_method = "data-based" if data_available else "image-based"
        unavailable_method = "image-based" if data_available else "data-based"
        st.warning(f"⚠️ **Partial availability:** {available_method.title()} detection is available, but {unavailable_method} detection is currently unavailable.")
    else:
        st.error("❌ **System unavailable:** Both detection methods are currently unavailable. Please check the model files and try again.")

    # Additional guidance
    if not (data_available and image_available):
        with st.expander("💡 Troubleshooting Tips", expanded=False):
            st.markdown("""
            **If a detection method is unavailable:**

            1. **Check model files:** Ensure the required model files are present in the correct directories
            2. **Refresh the page:** Try reloading the application
            3. **Check logs:** Look for error messages in the console or logs
            4. **Contact support:** If issues persist, contact the development team

            **Model file locations:**
            - Data model: `model/alzheimer_model.pkl`
            - Image model: `Image_based_Alzehimer/Alzheimer_Detection-main/Models/alzheimer_efficientnet_model.pth`
            """)

    st.markdown("---")
