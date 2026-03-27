import time
import joblib
import pandas as pd
from config import *
import streamlit as st
from ._navigation_component import (
    render_breadcrumb, 
    render_method_switcher, 
    render_results_nav, 
    render_page_header,
    inject_navigation_css,
    NavigationComponent
)
from ._results_component import display_standardized_results
from ._error_handler import (
    ErrorHandler, 
    InputValidationError, 
    ModelLoadError,
    model_manager,
    error_handler_decorator
)

def prediction_page():
    # Initialize navigation component and inject CSS
    nav_component = NavigationComponent()
    inject_navigation_css()
    
    # Handle navigation state
    nav_target = nav_component.handle_navigation_state()
    if nav_target:
        return  # Let the main app handle the navigation
    
    # Render breadcrumb navigation
    render_breadcrumb("Predict Alzheimer's (Data)")
    
    # Render page header with description
    render_page_header(
        "Data-Based Alzheimer's Detection", 
        "Enter patient clinical data and demographics for AI-powered prediction"
    )
    
    # Render method switching buttons (excluding current method)
    render_method_switcher(current_method="data", show_home=True)
    
    def convert_to_one_hot(selected_category, all_categories):
            one_hot = [True if category == selected_category else False for category in all_categories]
            for value in one_hot:
                user_input.append(value)

    @error_handler_decorator("prediction")
    def predict_alzheimer(input_data):
        """
        Predict Alzheimer's condition using the data-based model.
        
        Args:
            input_data: Preprocessed patient data
            
        Returns:
            Prediction result or None if prediction fails
        """
        # Try to get existing model or load it
        model = model_manager.get_model('data')
        if model is None:
            model = model_manager.load_data_model()
            
        if model is None:
            return None
            
        try:
            predictions = model.predict(input_data)
            return predictions
        except Exception as e:
            ErrorHandler.display_error_message(
                "prediction",
                "Failed to generate prediction",
                f"Model prediction error: {str(e)}",
                show_fallback=True,
                fallback_method="image-based"
            )
            return None

    # Check if we should show results from a previous prediction
    show_results = st.session_state.get("show_data_prediction_results", False)
    
    if not show_results:
        # Add comprehensive user guidance
        st.info("""
        **📋 Data Entry Guidelines:**
        Fill in all fields with accurate patient information. Hover over field labels for detailed help.
        For best results, ensure all data is from recent assessments.
        """)
        
        with st.expander("ℹ️ Need help with data entry? Click here for detailed guidance"):
            st.markdown("""
            **Patient Information:**
            - **Age**: Current age in years (0-122)
            - **Gender**: Biological sex as recorded in medical records
            - **Education**: Total years of formal education completed
            
            **Demographics:**
            - **Ethnicity**: Hispanic/Latino heritage classification
            - **Race**: Primary racial category for medical classification
            
            **Genetic Information:**
            - **APOE Allele**: Number of APOE4 alleles (0, 1, or 2)
            - **APOE Genotype**: Specific genetic variant combination
            - **Imputed Genotype**: Whether genetic data was estimated vs. directly tested
            
            **Cognitive Assessment:**
            - **MMSE Score**: Mini-Mental State Examination score (0-30, higher is better)
            """)
        
        st.subheader("👤 Patient Information")

        age = st.number_input(
            "Age", 
            min_value=0, 
            max_value=122, 
            step=1, 
            value=65,
            help="Patient's current age in years. Most Alzheimer's cases occur after age 65."
        )
        
        gender = st.selectbox(
            "Gender", 
            ("Male", "Female"),
            help="Biological sex as recorded in medical records. Gender can influence Alzheimer's risk patterns."
        )
        
        education = st.number_input(
            "Years of Education", 
            min_value=0, 
            value=12,
            help="Total years of formal education completed. Higher education may provide cognitive reserve against Alzheimer's."
        )

        st.write("<br>", unsafe_allow_html=True)

        st.subheader("🌍 Demographics")
        
        ethnicity = st.radio(
            "Ethnicity", 
            ("Hisp/Latino", "Not Hisp/Latino", "Unknown"),
            help="Hispanic or Latino heritage classification. Select 'Unknown' if information is not available."
        )
        
        race_cat = st.radio(
            "Race Category", 
            ("White", "Black", "Asian"),
            help="Primary racial category for medical classification. Different populations may have varying Alzheimer's risk factors."
        )

        st.write("<br>", unsafe_allow_html=True)

        st.subheader("🧬 Genetic Information")
        
        st.info("💡 **Genetic Testing Info**: APOE genotype is determined through genetic testing. If unavailable, select the most appropriate option or consult genetic counseling.")
        
        apoe_allele_type = st.selectbox(
            "APOE Allele Type", 
            ["APOE4_0", "APOE4_1", "APOE4_2"],
            help="Number of APOE4 alleles: 0 = no APOE4 alleles, 1 = one APOE4 allele, 2 = two APOE4 alleles. APOE4 increases Alzheimer's risk."
        )
        
        apoe_genotype = st.selectbox(
            "APOE4 Genotype", 
            ("2,2", "2,3", "2,4", "3,3", "3,4", "4,4"),
            help="Specific APOE genotype combination. 4,4 carries highest risk, while 2,2 and 2,3 may be protective."
        )
        
        imputed_genotype = st.radio(
            "Imputed Genotype", 
            ("True", "False"),
            help="True = genotype was estimated/imputed from other data. False = genotype was directly determined through genetic testing."
        )

        st.subheader("🧠 Cognitive Assessment")
        
        st.info("📊 **MMSE Scoring**: Mini-Mental State Examination scores range from 0-30. Normal: 24-30, Mild impairment: 18-23, Moderate: 12-17, Severe: <12")
        
        mmse = st.number_input(
            "MMSE Score", 
            min_value=0, 
            max_value=30, 
            step=1,
            help="Mini-Mental State Examination score (0-30). Higher scores indicate better cognitive function. Should be from recent professional assessment."
        )

        st.write("<br>", unsafe_allow_html=True)
        predict_button = st.button("🔍 Predict Alzheimer's Condition", type="primary")
        st.write("")

        loading_bar = st.empty()
        if predict_button:
            # Validate inputs before processing
            try:
                ErrorHandler.validate_data_inputs(
                    age=age,
                    education=education,
                    mmse=mmse,
                    gender=gender,
                    ethnicity=ethnicity,
                    race_cat=race_cat,
                    apoe_allele_type=apoe_allele_type,
                    apoe_genotype=apoe_genotype,
                    imputed_genotype=imputed_genotype
                )
            except InputValidationError as e:
                ErrorHandler.display_error_message(
                    "input",
                    "Please correct the following input errors:",
                    str(e)
                )
                return
            
            # Check if data model is available
            if not model_manager.is_model_available('data'):
                # Try to load the model
                if model_manager.load_data_model() is None:
                    return  # Error already displayed by model manager
            loading_bar.write("Thank you for entering the patient's information.")
            progress_text = "Please wait, we're predicting your clinical condition..."
            my_bar = loading_bar.progress(0, text=progress_text)

            for percent_complete in range(100):
                time.sleep(0.02)
                my_bar.progress(percent_complete + 1, text=progress_text)

            user_input = [age, education, mmse]

            convert_to_one_hot("PTRACCAT_" + race_cat, PTRACCAT_CATEGORIES)
            convert_to_one_hot("APOE Genotype_" + apoe_genotype, APOE_CATEGORIES)
            convert_to_one_hot("PTETHCAT_" + ethnicity, PTHETHCAT_CATEGORIES)
            convert_to_one_hot(apoe_allele_type, APOE4_CATEGORIES)
            convert_to_one_hot("PTGENDER_" + gender, PTGENDER_CATEGORIES)
            convert_to_one_hot("imputed_genotype_" + imputed_genotype, IMPUTED_CATEGORIES)

            data = pd.DataFrame([user_input])
            predicted_condition = predict_alzheimer(data)
            
            loading_bar.empty()

            if predicted_condition is not None:
                # Store results in session state for navigation
                st.session_state.data_prediction_result = {
                    "condition": predicted_condition[0],
                    "abbreviation": ABBREVIATION[predicted_condition[0]],
                    "description": CONDITION_DESCRIPTION[predicted_condition[0]]
                }
                st.session_state.show_data_prediction_results = True
                st.rerun()
            else:
                st.error("Prediction failed. Please try again or contact support.")
    
    else:
        # Display results using standardized component
        result = st.session_state.get("data_prediction_result", {})
        if result:
            # Use the standardized results display component
            display_standardized_results("data", result, show_navigation=True)
