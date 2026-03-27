import streamlit as st
from PIL import Image
import os
import torch
from torchvision import transforms
from efficientnet_pytorch import EfficientNet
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

def prediction_page_image():
    # Inject navigation CSS
    inject_navigation_css()
    
    # Handle navigation state
    nav_component = NavigationComponent()
    nav_target = nav_component.handle_navigation_state()
    if nav_target:
        return  # Let the main app handle the navigation
    
    # Render breadcrumb navigation
    render_breadcrumb("Predict Alzheimer's (Image)")
    
    # Render page header
    render_page_header(
        "Alzheimer's Disease Detection using MRI Images",
        "Upload an MRI brain scan image to get an AI-powered prediction"
    )
    
    # Render method switching buttons
    render_method_switcher(current_method="image")

    # Adjust path to the model
    MODEL_PATH = os.path.join('Image_based_Alzehimer', 'Alzheimer_Detection-main', 'Src', 'alzheimer_efficientnet_model.pth')

    # Load model using error handler
    model = model_manager.get_model('image')
    if model is None:
        model = model_manager.load_image_model(MODEL_PATH)
    
    model_loaded = model is not None

    # Preprocess image
    def preprocess(image):
        transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])
        image = transform(image)
        image = image.unsqueeze(0)
        return image

    # Predict
    @error_handler_decorator("prediction")
    def predict(image):
        """
        Predict Alzheimer's condition using the image-based model.
        
        Args:
            image: Preprocessed image tensor
            
        Returns:
            Prediction index or None if prediction fails
        """
        if model is None:
            ErrorHandler.display_error_message(
                "model",
                "Image prediction model is not available",
                "The model failed to load properly",
                show_fallback=True,
                fallback_method="data-based"
            )
            return None
            
        try:
            with torch.no_grad():
                output = model(image)
                _, predicted = torch.max(output, 1)
            return predicted.item()
        except Exception as e:
            ErrorHandler.display_error_message(
                "prediction",
                "Failed to process image prediction",
                f"Model inference error: {str(e)}",
                show_fallback=True,
                fallback_method="data-based"
            )
            return None

    # Check if we should show results from a previous prediction
    show_results = st.session_state.get("show_image_prediction_results", False)
    
    if not show_results:
        # Add comprehensive user guidance for image upload
        st.info("""
        **🖼️ Image Upload Guidelines:**
        Upload a high-quality brain MRI scan in JPG, JPEG, or PNG format. 
        Ensure the image shows clear brain structures and proper orientation.
        """)
        
        with st.expander("ℹ️ Need help with image requirements? Click here for detailed guidance"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                **✅ Good Quality Images:**
                - Clear brain tissue contrast
                - Minimal motion artifacts
                - Proper medical imaging orientation
                - High resolution (512x512+ recommended)
                - Standard MRI scan views (axial, sagittal, coronal)
                """)
            
            with col2:
                st.markdown("""
                **❌ Avoid These Issues:**
                - Blurry or motion-affected scans
                - Extreme over/under-exposure
                - Non-medical images
                - Low resolution images
                - Images with significant artifacts
                """)
            
            st.markdown("""
            **📋 Supported Formats:**
            - JPG/JPEG: Most common format for medical images
            - PNG: High quality, lossless compression
            
            **🎯 Best Practices:**
            - Use images from professional medical equipment
            - Ensure proper patient positioning during scan
            - Verify image shows complete brain structures
            - Check that contrast allows clear tissue differentiation
            """)
        
        st.subheader("🧠 Upload MRI Brain Scan")
        
        st.markdown("""
        **Instructions:**
        1. Click "Browse files" below or drag and drop your MRI image
        2. Wait for the image to upload and display
        3. Review the uploaded image for quality
        4. The system will automatically analyze the image
        """)

        # Load image with enhanced guidance
        uploaded_file = st.file_uploader(
            "Choose an MRI image...", 
            type=["jpg", "jpeg", "png"],
            help="Upload a brain MRI scan image. Supported formats: JPG, JPEG, PNG. Maximum file size: 200MB."
        )
        
        if uploaded_file is not None:
            # Validate image input
            try:
                ErrorHandler.validate_image_input(uploaded_file)
            except InputValidationError as e:
                ErrorHandler.display_error_message(
                    "input",
                    "Invalid image file",
                    str(e)
                )
                return
            
            # Check if model is loaded
            if not model_loaded:
                ErrorHandler.display_error_message(
                    "model",
                    "Image prediction model is not available",
                    "The model failed to load. Please try the data-based method instead.",
                    show_fallback=True,
                    fallback_method="data-based"
                )
                return
            
            try:
                image = Image.open(uploaded_file).convert('RGB')  # Ensure image is RGB
                st.image(image, caption='Uploaded MRI.', use_column_width=True)
                st.write("Classifying...")
                
                preprocessed_image = preprocess(image)
                label = predict(preprocessed_image)
                
                if label is not None:
                    labels = ['mild Alzheimer\'s Disease', 'moderate Alzheimer\'s Disease', 'non-demented', 'very mild Alzheimer\'s Disease']
                    
                    # Process results
                    if label in range(len(labels)):
                        # Prepare result data for standardized display
                        result_data = {
                            "method": "image",
                            "result": labels[label],
                            "confidence": None  # EfficientNet model doesn't provide confidence scores in this implementation
                        }
                        
                        # Store result in session state for navigation
                        st.session_state.prediction_result = result_data
                        st.session_state.show_image_prediction_results = True
                        st.rerun()
                    else:
                        ErrorHandler.display_error_message(
                            "prediction",
                            "Invalid prediction result",
                            f"Model returned unexpected label: {label}",
                            show_fallback=True,
                            fallback_method="data-based"
                        )
                        
            except Exception as e:
                ErrorHandler.display_error_message(
                    "prediction",
                    "Failed to process image",
                    f"Image processing error: {str(e)}",
                    show_fallback=True,
                    fallback_method="data-based"
                )
    
    else:
        # Display results using standardized component
        result = st.session_state.get("prediction_result", {})
        if result:
            # Use the standardized results display component
            display_standardized_results("image", result, show_navigation=True)
