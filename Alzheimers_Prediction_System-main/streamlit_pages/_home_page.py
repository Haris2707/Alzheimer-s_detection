import streamlit as st
from config import BANNER
from streamlit_pages._method_selection import render_method_selection, inject_method_selection_css
from streamlit_pages._navigation_component import inject_navigation_css, render_breadcrumb
from streamlit_pages._system_status import display_system_status

def home_page():
    """
    Enhanced home page with method selection interface.
    
    Integrates method selection cards with preserved educational content
    about Alzheimer's disease, providing clear guidance for users to choose
    the appropriate detection method.
    
    Requirements: 1.1, 5.1, 5.2, 5.3
    """
    # Inject CSS styles for enhanced UI
    inject_navigation_css()
    inject_method_selection_css()
    
    # Render breadcrumb navigation
    render_breadcrumb("Home")
    
    # Display banner
    st.image(BANNER)
    
    # Welcome section with clear call-to-action
    st.markdown("""
    # Welcome to the Unified Alzheimer's Detection System
    
    Choose from two advanced detection methods to assess Alzheimer's disease risk. 
    Our system combines clinical data analysis and medical imaging to provide comprehensive screening tools.
    """)
    
    # System status display
    display_system_status()
    
    st.markdown("---")
    
    # Method selection interface - main feature
    render_method_selection()
    
    # Educational content section (preserved from original)
    st.markdown("---")
    st.markdown("## 📚 Learn About Alzheimer's Disease")
    
    # Create expandable sections for better organization
    with st.expander("🧠 Introduction to Alzheimer's Disease", expanded=False):
        st.write("""
        Alzheimer's disease (AD) is a progressive neurodegenerative disease. Though best known for its role in declining memory function, symptoms also include: difficulty thinking and reasoning, making judgements and decisions, and planning and performing familiar tasks. It may also cause alterations in personality and behavior. The cause of AD is not well understood. There is thought to be a significant hereditary component. For example, a variation of the APOE gene, APOE e4, increases risk of Alzheimer's disease.
        """)

    with st.expander("⚡ Why Early Detection Matters", expanded=False):
        st.write("""
        Early detection of Alzheimer's disease is paramount because it offers the best chance for effective treatment and improved quality of life. Identifying the condition at its onset allows for timely interventions, which can slow its progression and enable individuals and their families to plan for the future. Early detection also facilitates access to support services and clinical trials, fostering hope for more effective therapies in the fight against this devastating disease.
        """)

    with st.expander("🎯 Purpose of This Project", expanded=False):
        st.write("""
        The purpose of this project is to develop machine learning models for the early prediction of Alzheimer's disease. Alzheimer's disease is a devastating neurodegenerative disorder that affects millions of individuals worldwide. Early detection is crucial for better patient care and the development of potential interventions. This project leverages machine learning techniques to create predictive models that can identify individuals at risk of Alzheimer's disease based on relevant clinical data and medical imaging.
        """)
    
    # Additional guidance section
    st.markdown("---")
    st.markdown("### 💡 Getting Started")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        **New to the system?**
        
        Start by reading about Alzheimer's disease above, then choose the detection method that matches your available data.
        """)
    
    with col2:
        st.success("""
        **Ready to begin?**
        
        Select your preferred detection method above. Both methods provide reliable screening results when used appropriately.
        """)
    
    # Help and Documentation Section
    st.markdown("---")
    st.markdown("### 📚 Help & Documentation")
    
    help_col1, help_col2, help_col3 = st.columns(3)
    
    with help_col1:
        st.markdown("""
        **📖 User Guide**
        
        Comprehensive instructions for using both detection methods, including step-by-step guides and best practices.
        
        [View User Guide](USER_GUIDE.md)
        """)
    
    with help_col2:
        st.markdown("""
        **❓ FAQ**
        
        Answers to frequently asked questions about the system, troubleshooting, and medical considerations.
        
        [View FAQ](FAQ.md)
        """)
    
    with help_col3:
        st.markdown("""
        **🔧 Technical Support**
        
        Having technical issues? Check our troubleshooting guide or contact support for assistance.
        
        [Get Support](mailto:arpitsengar99@gmail.com)
        """)
    
    # Important disclaimer
    st.markdown("---")
    st.warning("""
    **⚠️ Important Disclaimer:** This system is designed for screening and research purposes only. 
    Results should not be considered as definitive medical diagnoses. Always consult with qualified 
    healthcare professionals for accurate diagnosis and medical advice.
    """)