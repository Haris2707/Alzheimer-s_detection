"""
Standardized Results Display Component for Unified Alzheimer's Detection System

This module provides consistent results display across both prediction methods:
- Data-based predictions (clinical data analysis)
- Image-based predictions (MRI scan analysis)

Features:
- Consistent styling and formatting
- Method switching options
- Navigation controls
- Error handling

Requirements: 2.3, 3.3, 4.3
"""

import streamlit as st
from typing import Dict, Optional, Any
from ._navigation_component import render_results_nav


class ResultsDisplayComponent:
    """Standardized results display component for both prediction methods."""
    
    def __init__(self):
        """Initialize the results display component."""
        self.result_styles = self._get_result_styles()
    
    def display_prediction_results(
        self, 
        method: str, 
        prediction_data: Dict[str, Any], 
        show_navigation: bool = True
    ):
        """
        Display prediction results in a standardized format.
        
        Args:
            method: The prediction method used ("data" or "image")
            prediction_data: Dictionary containing prediction results
            show_navigation: Whether to show navigation options
        """
        # Inject custom CSS for results styling
        st.markdown(self.result_styles, unsafe_allow_html=True)
        
        # Display success indicator
        st.success("🎉 Prediction Complete!")
        
        # Create main results container
        with st.container():
            st.markdown('<div class="results-container">', unsafe_allow_html=True)
            
            # Display method indicator
            method_info = self._get_method_info(method)
            st.markdown(
                f'<div class="method-indicator">'
                f'<span class="method-icon">{method_info["icon"]}</span>'
                f'<span class="method-name">{method_info["name"]}</span>'
                f'</div>', 
                unsafe_allow_html=True
            )
            
            # Display prediction results based on method
            if method == "data":
                self._display_data_results(prediction_data)
            elif method == "image":
                self._display_image_results(prediction_data)
            else:
                st.error(f"Unknown prediction method: {method}")
                return
            
            # Display confidence score if available
            if "confidence" in prediction_data and prediction_data["confidence"] is not None:
                self._display_confidence_score(prediction_data["confidence"])
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Display navigation options
        if show_navigation:
            self._display_results_navigation(method)
    
    def _display_data_results(self, prediction_data: Dict[str, Any]):
        """Display results for data-based predictions."""
        condition = prediction_data.get("condition", "Unknown")
        abbreviation = prediction_data.get("abbreviation", condition)
        description = prediction_data.get("description", "No description available.")
        
        # Main prediction display
        st.markdown("### 🔬 Clinical Assessment Results")
        
        # Condition with abbreviation
        st.markdown(
            f'<div class="prediction-result">'
            f'<div class="condition-header">Predicted Condition:</div>'
            f'<div class="condition-main">{abbreviation}</div>'
            f'<div class="condition-full">({condition})</div>'
            f'</div>',
            unsafe_allow_html=True
        )
        
        # Description
        st.markdown(
            f'<div class="description-container">'
            f'<div class="description-header">Clinical Interpretation:</div>'
            f'<div class="description-text">{description}</div>'
            f'</div>',
            unsafe_allow_html=True
        )
    
    def _display_image_results(self, prediction_data: Dict[str, Any]):
        """Display results for image-based predictions."""
        result = prediction_data.get("result", "Unknown")
        
        # Main prediction display
        st.markdown("### 🧠 MRI Analysis Results")
        
        # Format the result for better display
        formatted_result = self._format_image_result(result)
        
        st.markdown(
            f'<div class="prediction-result">'
            f'<div class="condition-header">MRI Classification:</div>'
            f'<div class="condition-main">{formatted_result["main"]}</div>'
            f'<div class="condition-full">{formatted_result["detail"]}</div>'
            f'</div>',
            unsafe_allow_html=True
        )
        
        # Add interpretation
        interpretation = self._get_image_interpretation(result)
        st.markdown(
            f'<div class="description-container">'
            f'<div class="description-header">Clinical Interpretation:</div>'
            f'<div class="description-text">{interpretation}</div>'
            f'</div>',
            unsafe_allow_html=True
        )
    
    def _display_confidence_score(self, confidence: float):
        """Display confidence score with visual indicator."""
        confidence_percent = confidence * 100 if confidence <= 1.0 else confidence
        
        # Determine confidence level and color
        if confidence_percent >= 80:
            level = "High"
            color = "#28a745"
        elif confidence_percent >= 60:
            level = "Medium"
            color = "#ffc107"
        else:
            level = "Low"
            color = "#dc3545"
        
        st.markdown(
            f'<div class="confidence-container">'
            f'<div class="confidence-header">Prediction Confidence:</div>'
            f'<div class="confidence-bar-container">'
            f'<div class="confidence-bar" style="width: {confidence_percent}%; background-color: {color};"></div>'
            f'</div>'
            f'<div class="confidence-text" style="color: {color};">'
            f'{confidence_percent:.1f}% ({level} Confidence)'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True
        )
    
    def _display_results_navigation(self, method: str):
        """Display navigation options after results."""
        st.markdown("---")
        
        # Use the existing navigation component
        render_results_nav(method)
        
        # Add additional action button for new prediction with same method
        st.markdown('<div class="action-buttons">', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button(
                "🔄 Make Another Prediction", 
                key="new_prediction_standardized",
                help=f"Start a new {self._get_method_info(method)['name'].lower()} prediction"
            ):
                self._clear_prediction_results(method)
                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    def _format_image_result(self, result: str) -> Dict[str, str]:
        """Format image prediction result for display."""
        # Map image results to more user-friendly format
        result_mapping = {
            "non-demented": {
                "main": "Normal",
                "detail": "No signs of dementia detected"
            },
            "very mild Alzheimer's Disease": {
                "main": "Very Mild AD",
                "detail": "Very mild Alzheimer's Disease"
            },
            "mild Alzheimer's Disease": {
                "main": "Mild AD", 
                "detail": "Mild Alzheimer's Disease"
            },
            "moderate Alzheimer's Disease": {
                "main": "Moderate AD",
                "detail": "Moderate Alzheimer's Disease"
            }
        }
        
        return result_mapping.get(result, {
            "main": result.title(),
            "detail": result
        })
    
    def _get_image_interpretation(self, result: str) -> str:
        """Get clinical interpretation for image results."""
        interpretations = {
            "non-demented": "The MRI scan shows normal brain structure with no significant signs of neurodegeneration associated with Alzheimer's disease.",
            "very mild Alzheimer's Disease": "The MRI scan shows very early signs of brain changes that may be associated with the initial stages of Alzheimer's disease.",
            "mild Alzheimer's Disease": "The MRI scan shows mild brain atrophy and structural changes consistent with early-stage Alzheimer's disease.",
            "moderate Alzheimer's Disease": "The MRI scan shows moderate brain atrophy and structural changes consistent with progressed Alzheimer's disease."
        }
        
        return interpretations.get(result, "The MRI scan has been analyzed using deep learning algorithms to assess potential signs of Alzheimer's disease.")
    
    def _get_method_info(self, method: str) -> Dict[str, str]:
        """Get display information for the prediction method."""
        method_info = {
            "data": {
                "name": "Data-Based Analysis",
                "icon": "📊"
            },
            "image": {
                "name": "Image-Based Analysis", 
                "icon": "🧠"
            }
        }
        
        return method_info.get(method, {"name": "Unknown Method", "icon": "❓"})
    
    def _clear_prediction_results(self, method: str):
        """Clear prediction results from session state."""
        if method == "data":
            if "show_data_prediction_results" in st.session_state:
                st.session_state.show_data_prediction_results = False
            if "data_prediction_result" in st.session_state:
                del st.session_state.data_prediction_result
        elif method == "image":
            if "show_image_prediction_results" in st.session_state:
                st.session_state.show_image_prediction_results = False
            if "prediction_result" in st.session_state:
                del st.session_state.prediction_result
    
    def _get_result_styles(self) -> str:
        """Get CSS styles for results display."""
        return """
        <style>
        .results-container {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
            border-radius: 15px;
            padding: 25px;
            margin: 20px 0;
            border: 1px solid rgba(255, 255, 255, 0.2);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        }
        
        .method-indicator {
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 20px;
            padding: 10px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        .method-icon {
            font-size: 24px;
            margin-right: 10px;
        }
        
        .method-name {
            font-size: 18px;
            font-weight: 600;
            color: #ffffff;
        }
        
        .prediction-result {
            text-align: center;
            margin: 25px 0;
            padding: 20px;
            background: rgba(255, 255, 255, 0.08);
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.15);
        }
        
        .condition-header {
            font-size: 16px;
            color: #ffffff99;
            margin-bottom: 10px;
            font-weight: 500;
        }
        
        .condition-main {
            font-size: 32px;
            font-weight: bold;
            color: #ffffff;
            margin: 10px 0;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
        }
        
        .condition-full {
            font-size: 18px;
            color: #ffffff88;
            font-style: italic;
        }
        
        .description-container {
            margin: 20px 0;
            padding: 20px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            border-left: 4px solid rgba(255, 255, 255, 0.3);
        }
        
        .description-header {
            font-size: 16px;
            font-weight: 600;
            color: #ffffff;
            margin-bottom: 12px;
        }
        
        .description-text {
            font-size: 15px;
            line-height: 1.6;
            color: #ffffff99;
        }
        
        .confidence-container {
            margin: 20px 0;
            padding: 15px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
        }
        
        .confidence-header {
            font-size: 14px;
            color: #ffffff99;
            margin-bottom: 8px;
        }
        
        .confidence-bar-container {
            width: 100%;
            height: 8px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 4px;
            overflow: hidden;
            margin-bottom: 8px;
        }
        
        .confidence-bar {
            height: 100%;
            border-radius: 4px;
            transition: width 0.3s ease;
        }
        
        .confidence-text {
            font-size: 14px;
            font-weight: 600;
            text-align: center;
        }
        
        .action-buttons {
            margin-top: 20px;
            text-align: center;
        }
        
        /* Responsive design */
        @media (max-width: 768px) {
            .results-container {
                padding: 15px;
                margin: 10px 0;
            }
            
            .condition-main {
                font-size: 24px;
            }
            
            .method-name {
                font-size: 16px;
            }
        }
        </style>
        """


# Convenience functions for easy import and use
def display_standardized_results(
    method: str, 
    prediction_data: Dict[str, Any], 
    show_navigation: bool = True
):
    """
    Convenience function to display standardized prediction results.
    
    Args:
        method: The prediction method used ("data" or "image")
        prediction_data: Dictionary containing prediction results
        show_navigation: Whether to show navigation options
    """
    results_component = ResultsDisplayComponent()
    results_component.display_prediction_results(method, prediction_data, show_navigation)


def clear_prediction_state(method: str):
    """
    Convenience function to clear prediction state for a specific method.
    
    Args:
        method: The prediction method ("data" or "image")
    """
    results_component = ResultsDisplayComponent()
    results_component._clear_prediction_results(method)