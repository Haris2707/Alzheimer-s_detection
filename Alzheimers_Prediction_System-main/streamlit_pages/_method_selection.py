"""
Method Selection Component for Unified Alzheimer's Detection System

This module provides method selection cards for the home page, allowing users to choose
between data-based and image-based detection methods with clear descriptions and navigation.

Requirements: 1.1, 1.2, 1.3, 5.1, 5.2
"""

import streamlit as st
from typing import Dict, Any
from config import DETECTION_METHODS
from ._error_handler import model_manager
from ._system_status import get_method_availability_badge


class MethodSelectionComponent:
    """Component for displaying and handling method selection on the home page."""
    
    def __init__(self):
        """Initialize the method selection component."""
        self.methods = DETECTION_METHODS
    
    def render_method_selection_cards(self):
        """
        Render method selection cards for both detection methods.
        
        This creates visually distinct cards for data-based and image-based detection
        with descriptions, requirements, and navigation buttons.
        
        Requirements: 1.1, 1.2, 1.3, 5.1, 5.2
        """
        st.markdown("## Choose Your Detection Method")
        st.markdown("Select the most appropriate method based on your available data:")
        
        # Create two columns for the method cards
        col1, col2 = st.columns(2, gap="large")
        
        with col1:
            self._render_data_method_card()
        
        with col2:
            self._render_image_method_card()
        
        # Add guidance section
        self._render_method_guidance()
    
    def _render_data_method_card(self):
        """Render the data-based detection method card."""
        method_info = self.methods["data"]
        availability_badge = get_method_availability_badge("data")
        is_available = model_manager.is_model_available("data")
        
        # Card container with custom styling
        st.markdown(
            f"""
            <div class="method-card {'method-card-disabled' if not is_available else ''}" id="data-method-card">
                <div style="text-align: center; margin-bottom: 15px;">
                    <span style="font-size: 3em;">{method_info["icon"]}</span>
                </div>
                <h3 style="text-align: center; color: #ffffff; margin-bottom: 10px;">
                    {method_info["name"]}
                </h3>
                <div style="text-align: center; margin-bottom: 15px;">
                    {availability_badge}
                </div>
                <p style="color: #ffffff99; text-align: center; margin-bottom: 20px;">
                    {method_info["description"]}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Requirements section
        st.markdown("**📋 What you'll need:**")
        requirements = [
            "Patient age and gender",
            "Education level",
            "Ethnicity and race information", 
            "APOE genotype data",
            "MMSE cognitive assessment score"
        ]
        
        for req in requirements:
            st.markdown(f"• {req}")
        
        st.markdown("**⏱️ Time required:** ~2-3 minutes")
        st.markdown("**🎯 Best for:** Clinical assessments, research studies")
        
        # Navigation button
        button_disabled = not is_available
        button_text = "📊 Start Data-Based Detection" if is_available else "📊 Data-Based Detection (Unavailable)"
        button_help = "Begin prediction using clinical and demographic data" if is_available else "This method is currently unavailable due to model loading issues"
        
        if st.button(
            button_text,
            key="start_data_detection",
            help=button_help,
            use_container_width=True,
            disabled=button_disabled
        ):
            if is_available:
                st.session_state.navigation_target = method_info["page"]
                st.rerun()
        
        if not is_available:
            st.warning("⚠️ Data-based detection is currently unavailable. The prediction model failed to load.")
    
    def _render_image_method_card(self):
        """Render the image-based detection method card."""
        method_info = self.methods["image"]
        availability_badge = get_method_availability_badge("image")
        is_available = model_manager.is_model_available("image")
        
        # Card container with custom styling
        st.markdown(
            f"""
            <div class="method-card {'method-card-disabled' if not is_available else ''}" id="image-method-card">
                <div style="text-align: center; margin-bottom: 15px;">
                    <span style="font-size: 3em;">{method_info["icon"]}</span>
                </div>
                <h3 style="text-align: center; color: #ffffff; margin-bottom: 10px;">
                    {method_info["name"]}
                </h3>
                <div style="text-align: center; margin-bottom: 15px;">
                    {availability_badge}
                </div>
                <p style="color: #ffffff99; text-align: center; margin-bottom: 20px;">
                    {method_info["description"]}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Requirements section
        st.markdown("**🖼️ What you'll need:**")
        requirements = [
            "Brain MRI scan image",
            "Supported formats: JPG, JPEG, PNG",
            "Clear, high-quality medical image",
            "Proper brain scan orientation"
        ]
        
        for req in requirements:
            st.markdown(f"• {req}")
        
        st.markdown("**⏱️ Time required:** ~1-2 minutes")
        st.markdown("**🎯 Best for:** Medical imaging, radiological analysis")
        
        # Navigation button
        button_disabled = not is_available
        button_text = "🧠 Start Image-Based Detection" if is_available else "🧠 Image-Based Detection (Unavailable)"
        button_help = "Begin prediction using brain MRI scans" if is_available else "This method is currently unavailable due to model loading issues"
        
        if st.button(
            button_text,
            key="start_image_detection",
            help=button_help,
            use_container_width=True,
            disabled=button_disabled
        ):
            if is_available:
                st.session_state.navigation_target = method_info["page"]
                st.rerun()
        
        if not is_available:
            st.warning("⚠️ Image-based detection is currently unavailable. The prediction model failed to load.")
    
    def _render_method_guidance(self):
        """Render comprehensive guidance section to help users choose the appropriate method."""
        st.markdown("---")
        st.markdown("### 🤔 Not sure which method to choose?")
        
        # Quick decision helper
        st.info("""
        **Quick Decision Helper:**
        - Have clinical data (age, MMSE, genetics)? → Use **Data-Based Detection**
        - Have brain MRI scans? → Use **Image-Based Detection**  
        - Have both? → Use **Both Methods** for comprehensive assessment
        """)
        
        # Create expandable guidance sections with enhanced content
        with st.expander("📊 When to use Data-Based Detection", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                **✅ Choose this method if you have:**
                - Complete clinical assessment data
                - Patient demographic information (age, gender, education)
                - APOE genotype results from genetic testing
                - MMSE cognitive test scores (0-30 scale)
                - Access to comprehensive medical records
                - Need for rapid screening results
                """)
            
            with col2:
                st.markdown("""
                **🎯 Best use cases:**
                - Routine clinical screenings
                - Large-scale population studies
                - Research with demographic data
                - When imaging is not available
                - Quick risk assessments
                - Longitudinal patient monitoring
                """)
            
            st.success("""
            **⚡ Advantages:**
            - Fast processing time (~30 seconds)
            - No image quality concerns
            - Works with standard clinical data
            - Suitable for large-scale screening
            - Reliable with complete data sets
            """)
        
        with st.expander("🧠 When to use Image-Based Detection", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                **✅ Choose this method if you have:**
                - High-quality brain MRI scans
                - Medical imaging expertise
                - Limited clinical data available
                - Need for visual confirmation
                - Access to radiological equipment
                - Structural analysis requirements
                """)
            
            with col2:
                st.markdown("""
                **🎯 Best use cases:**
                - Radiological analysis
                - Visual confirmation of findings
                - When clinical data is incomplete
                - Research on brain structure
                - Complementing clinical assessments
                - Educational demonstrations
                """)
            
            st.success("""
            **🔍 Advantages:**
            - Direct analysis of brain structure
            - Can detect subtle anatomical changes
            - Complements clinical assessments
            - Useful for radiological review
            - Visual evidence of changes
            """)
        
        with st.expander("🎯 Using Both Methods (Recommended)", expanded=False):
            st.markdown("""
            **🌟 Why use both methods together?**
            
            Combining both detection methods provides the most comprehensive assessment:
            
            **Cross-Validation:**
            - Verify results across different data types
            - Increase confidence in predictions
            - Identify potential inconsistencies
            
            **Comprehensive Analysis:**
            - Clinical data provides statistical risk factors
            - Imaging reveals structural brain changes
            - Together they offer complete picture
            
            **Professional Benefits:**
            - Better informed clinical decisions
            - Multiple perspectives on patient condition
            - Enhanced research validity
            """)
            
            st.info("""
            **💡 Workflow Suggestion:**
            1. Start with the method matching your primary data type
            2. Review initial results
            3. Use the second method for validation
            4. Compare and interpret both results together
            5. Consult healthcare professionals for comprehensive evaluation
            """)
        
        with st.expander("💡 General Recommendations & Best Practices", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                **📋 Before You Start:**
                - Gather all available data
                - Ensure data accuracy and completeness
                - Check image quality (for MRI scans)
                - Read the user guide if needed
                - Understand the screening purpose
                """)
            
            with col2:
                st.markdown("""
                **🎯 For Best Results:**
                - Use both methods when possible
                - Ensure high-quality input data
                - Consider results as screening tools
                - Consult healthcare professionals
                - Follow up with appropriate care
                """)
            
            st.warning("""
            **⚠️ Important Reminders:**
            - These are **screening tools only**, not diagnostic instruments
            - Results indicate risk probability, not definitive diagnosis
            - Always consult with qualified healthcare professionals
            - Consider results as part of comprehensive medical evaluation
            - Multiple factors influence Alzheimer's disease development
            """)
            
            st.markdown("""
            **📞 Need More Help?**
            - Check the [User Guide](USER_GUIDE.md) for detailed instructions
            - Review the troubleshooting section for common issues
            - Contact support team for technical problems
            - Consult healthcare providers for medical interpretation
            """)
    
    def render_method_comparison(self):
        """
        Render a comparison table of both methods.
        
        This provides a side-by-side comparison to help users understand
        the differences between detection methods.
        """
        st.markdown("### 📊 Method Comparison")
        
        comparison_data = {
            "Aspect": [
                "Data Required",
                "Processing Time", 
                "Accuracy Type",
                "Best Use Case",
                "Technical Requirements"
            ],
            "Data-Based Detection": [
                "Clinical & demographic data",
                "~30 seconds",
                "Statistical analysis",
                "Clinical screening",
                "Form completion"
            ],
            "Image-Based Detection": [
                "Brain MRI scans",
                "~1-2 minutes", 
                "Visual pattern recognition",
                "Radiological analysis",
                "Image upload"
            ]
        }
        
        # Display as a formatted table
        st.table(comparison_data)
    
    def get_method_selection_css(self) -> str:
        """
        Get CSS styles for method selection components.
        
        Returns:
            CSS string for method selection styling
        """
        return """
        <style>
        .method-card {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
            border-radius: 15px;
            padding: 25px;
            margin: 15px 0;
            border: 1px solid rgba(255, 255, 255, 0.2);
            transition: all 0.3s ease;
            backdrop-filter: blur(10px);
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }
        
        .method-card:hover {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.15), rgba(255, 255, 255, 0.08));
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
            border-color: rgba(255, 255, 255, 0.3);
        }
        
        .method-card-disabled {
            opacity: 0.6;
            background: linear-gradient(135deg, rgba(128, 128, 128, 0.1), rgba(128, 128, 128, 0.05));
            border-color: rgba(128, 128, 128, 0.2);
        }
        
        .method-card-disabled:hover {
            transform: none;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            background: linear-gradient(135deg, rgba(128, 128, 128, 0.1), rgba(128, 128, 128, 0.05));
        }
        
        .method-icon {
            font-size: 4em;
            margin-bottom: 15px;
            display: block;
            text-align: center;
        }
        
        .method-title {
            color: #ffffff;
            font-size: 1.5em;
            font-weight: bold;
            text-align: center;
            margin-bottom: 15px;
        }
        
        .method-description {
            color: #ffffff99;
            text-align: center;
            margin-bottom: 20px;
            line-height: 1.5;
        }
        
        .method-requirements {
            background-color: rgba(255, 255, 255, 0.05);
            padding: 15px;
            border-radius: 8px;
            margin: 15px 0;
        }
        
        .guidance-section {
            background-color: rgba(255, 255, 255, 0.03);
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            border-left: 4px solid rgba(255, 255, 255, 0.3);
        }
        
        .comparison-table {
            background-color: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
        }
        
        /* Button styling enhancements */
        .stButton > button {
            background: linear-gradient(135deg, #4CAF50, #45a049);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 12px 24px;
            font-weight: bold;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3);
        }
        
        .stButton > button:hover {
            background: linear-gradient(135deg, #45a049, #4CAF50);
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4);
        }
        
        /* Expandable section styling */
        .streamlit-expanderHeader {
            background-color: rgba(255, 255, 255, 0.05);
            border-radius: 5px;
        }
        
        .streamlit-expanderContent {
            background-color: rgba(255, 255, 255, 0.02);
            border-radius: 0 0 5px 5px;
        }
        </style>
        """


# Convenience functions for easy import and use
def render_method_selection():
    """Convenience function to render method selection cards."""
    component = MethodSelectionComponent()
    
    # Inject CSS styles
    st.markdown(component.get_method_selection_css(), unsafe_allow_html=True)
    
    # Render the method selection interface
    component.render_method_selection_cards()


def render_method_comparison():
    """Convenience function to render method comparison table."""
    component = MethodSelectionComponent()
    component.render_method_comparison()


def inject_method_selection_css():
    """Convenience function to inject method selection CSS."""
    component = MethodSelectionComponent()
    st.markdown(component.get_method_selection_css(), unsafe_allow_html=True)