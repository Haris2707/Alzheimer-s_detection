"""
Error Handling Utilities for Alzheimer's Prediction System

This module provides comprehensive error handling utilities for the unified
Alzheimer's detection application, including model loading errors, input
validation errors, and graceful fallback behaviors.

Requirements: 2.4, 3.4, 6.4
"""

import streamlit as st
import logging
import traceback
from typing import Optional, Dict, Any, Callable
from functools import wraps
import os
import joblib
import torch
from PIL import Image

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ModelLoadError(Exception):
    """Custom exception for model loading failures."""
    pass

class InputValidationError(Exception):
    """Custom exception for input validation failures."""
    pass

class PredictionError(Exception):
    """Custom exception for prediction failures."""
    pass

class ErrorHandler:
    """Centralized error handling for the Alzheimer's prediction system."""
    
    @staticmethod
    def display_error_message(error_type: str, message: str, details: Optional[str] = None, 
                            show_fallback: bool = True, fallback_method: Optional[str] = None):
        """
        Display standardized error messages with appropriate styling and guidance.
        
        Args:
            error_type: Type of error (model, input, prediction, system)
            message: Main error message to display
            details: Optional detailed error information
            show_fallback: Whether to show fallback options
            fallback_method: Alternative method to suggest
        """
        # Error styling
        error_styles = {
            "model": {"icon": "⚠️", "color": "#ff6b6b"},
            "input": {"icon": "❌", "color": "#ffa726"},
            "prediction": {"icon": "🔄", "color": "#42a5f5"},
            "system": {"icon": "🛠️", "color": "#ab47bc"}
        }
        
        style = error_styles.get(error_type, error_styles["system"])
        
        # Display main error
        st.error(f"{style['icon']} **{message}**")
        
        # Display details if provided
        if details:
            with st.expander("Technical Details", expanded=False):
                st.code(details, language="text")
        
        # Show guidance based on error type
        if error_type == "model":
            st.info("""
            **What you can do:**
            - Check if the model files are properly installed
            - Try refreshing the page
            - Contact support if the issue persists
            """)
            
            if show_fallback and fallback_method:
                st.info(f"💡 **Alternative:** Try the {fallback_method} detection method instead.")
                
        elif error_type == "input":
            st.info("""
            **Please check your input:**
            - Ensure all required fields are filled
            - Verify data formats and ranges
            - Review the guidance text for each field
            """)
            
        elif error_type == "prediction":
            st.info("""
            **Prediction failed:**
            - Please try again with the same input
            - If the issue persists, try the other detection method
            - Contact support if both methods fail
            """)
            
        # Add method switching buttons for fallback
        if show_fallback and fallback_method:
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                if fallback_method == "image-based":
                    if st.button("🧠 Try Image-Based Detection", type="secondary", use_container_width=True):
                        st.session_state.navigation_target = "Predict Alzheimer's (Image)"
                        st.rerun()
                elif fallback_method == "data-based":
                    if st.button("📊 Try Data-Based Detection", type="secondary", use_container_width=True):
                        st.session_state.navigation_target = "Predict Alzheimer's (Data)"
                        st.rerun()

    @staticmethod
    def handle_model_loading_error(model_type: str, error: Exception, fallback_method: Optional[str] = None):
        """
        Handle model loading errors with appropriate messaging and fallback options.
        
        Args:
            model_type: Type of model (data, image)
            error: The exception that occurred
            fallback_method: Alternative method to suggest
        """
        logger.error(f"Model loading failed for {model_type}: {str(error)}")
        
        error_messages = {
            "data": "Unable to load the data-based prediction model",
            "image": "Unable to load the image-based prediction model"
        }
        
        ErrorHandler.display_error_message(
            "model",
            error_messages.get(model_type, "Model loading failed"),
            f"Error details: {str(error)}",
            show_fallback=True,
            fallback_method=fallback_method
        )

    @staticmethod
    def validate_data_inputs(age: int, education: int, mmse: int, **kwargs) -> bool:
        """
        Validate data-based prediction inputs.
        
        Args:
            age: Patient age
            education: Years of education
            mmse: MMSE score
            **kwargs: Other input parameters
            
        Returns:
            True if all inputs are valid
            
        Raises:
            InputValidationError: If validation fails
        """
        errors = []
        
        # Age validation
        if not (0 <= age <= 122):
            errors.append("Age must be between 0 and 122 years")
            
        # Education validation
        if not (0 <= education <= 30):
            errors.append("Years of education must be between 0 and 30")
            
        # MMSE validation
        if not (0 <= mmse <= 30):
            errors.append("MMSE score must be between 0 and 30")
            
        # Check for required fields
        required_fields = ['gender', 'ethnicity', 'race_cat', 'apoe_allele_type', 
                          'apoe_genotype', 'imputed_genotype']
        
        for field in required_fields:
            if field in kwargs and not kwargs[field]:
                errors.append(f"{field.replace('_', ' ').title()} is required")
        
        if errors:
            error_message = "Input validation failed:\n" + "\n".join(f"• {error}" for error in errors)
            raise InputValidationError(error_message)
            
        return True

    @staticmethod
    def validate_image_input(uploaded_file) -> bool:
        """
        Validate image input for image-based prediction.
        
        Args:
            uploaded_file: Streamlit uploaded file object
            
        Returns:
            True if image is valid
            
        Raises:
            InputValidationError: If validation fails
        """
        if uploaded_file is None:
            raise InputValidationError("Please upload an image file")
            
        # Check file size (10MB limit)
        if uploaded_file.size > 10 * 1024 * 1024:
            raise InputValidationError("Image file size must be less than 10MB")
            
        # Check file type
        allowed_types = ['jpg', 'jpeg', 'png']
        file_type = uploaded_file.type.split('/')[-1].lower()
        if file_type not in allowed_types:
            raise InputValidationError(f"Image must be in {', '.join(allowed_types)} format")
            
        # Try to open and validate image
        try:
            image = Image.open(uploaded_file)
            image.verify()  # Verify it's a valid image
            uploaded_file.seek(0)  # Reset file pointer
            return True
        except Exception as e:
            raise InputValidationError(f"Invalid image file: {str(e)}")

    @staticmethod
    def safe_model_loader(model_path: str, model_type: str, loader_func: Callable):
        """
        Safely load a model with proper error handling.
        
        Args:
            model_path: Path to the model file
            model_type: Type of model (data, image)
            loader_func: Function to load the model
            
        Returns:
            Loaded model or None if loading fails
        """
        try:
            if not os.path.exists(model_path):
                raise ModelLoadError(f"Model file not found: {model_path}")
                
            model = loader_func(model_path)
            logger.info(f"Successfully loaded {model_type} model from {model_path}")
            return model
            
        except Exception as e:
            logger.error(f"Failed to load {model_type} model: {str(e)}")
            return None

    @staticmethod
    def safe_prediction(prediction_func: Callable, *args, **kwargs):
        """
        Safely execute a prediction with error handling.
        
        Args:
            prediction_func: Function to execute prediction
            *args: Arguments for prediction function
            **kwargs: Keyword arguments for prediction function
            
        Returns:
            Prediction result or None if prediction fails
        """
        try:
            result = prediction_func(*args, **kwargs)
            return result
        except Exception as e:
            logger.error(f"Prediction failed: {str(e)}")
            ErrorHandler.display_error_message(
                "prediction",
                "Prediction failed to complete",
                f"Error details: {str(e)}",
                show_fallback=True
            )
            return None

def error_handler_decorator(error_type: str = "system"):
    """
    Decorator for automatic error handling in functions.
    
    Args:
        error_type: Type of error to handle
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logger.error(f"Error in {func.__name__}: {str(e)}")
                ErrorHandler.display_error_message(
                    error_type,
                    f"An error occurred in {func.__name__}",
                    traceback.format_exc()
                )
                return None
        return wrapper
    return decorator

class ModelManager:
    """Manages model loading and availability status."""
    
    def __init__(self):
        self.models = {}
        self.model_status = {}
        
    def load_data_model(self, model_path: str = 'model/alzheimer_model.pkl'):
        """Load the data-based prediction model."""
        def loader(path):
            import warnings
            warnings.filterwarnings('ignore', category=UserWarning)
            return joblib.load(path)
            
        model = ErrorHandler.safe_model_loader(model_path, "data", loader)
        self.models['data'] = model
        self.model_status['data'] = model is not None
        return model
        
    def load_image_model(self, model_path: str):
        """Load the image-based prediction model."""
        def loader(path):
            import warnings
            warnings.filterwarnings('ignore', category=UserWarning)
            from efficientnet_pytorch import EfficientNet
            model = EfficientNet.from_pretrained('efficientnet-b0', num_classes=4)
            model.load_state_dict(torch.load(path, map_location=torch.device('cpu')))
            model.eval()
            return model
            
        model = ErrorHandler.safe_model_loader(model_path, "image", loader)
        self.models['image'] = model
        self.model_status['image'] = model is not None
        return model
        
    def get_model(self, model_type: str):
        """Get a loaded model by type."""
        return self.models.get(model_type)
        
    def is_model_available(self, model_type: str) -> bool:
        """Check if a model is available."""
        return self.model_status.get(model_type, False)
        
    def get_available_methods(self) -> list:
        """Get list of available detection methods."""
        return [method for method, available in self.model_status.items() if available]

# Global model manager instance
model_manager = ModelManager()