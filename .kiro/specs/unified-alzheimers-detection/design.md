# Design Document

## Overview

The unified Alzheimer's detection system will integrate two existing prediction methods into a single, cohesive Streamlit application. The design maintains the existing functionality of both the data-based prediction system (using clinical/demographic data) and the image-based prediction system (using MRI brain scans) while providing an improved user experience through a redesigned home page that clearly presents both options.

The application will use a modular architecture that preserves the existing model files and prediction logic while enhancing the navigation and user interface to create a seamless experience for users choosing between detection methods.

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Application                    │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────┐ │
│  │   Home Page     │  │  Navigation     │  │   Shared    │ │
│  │   (Enhanced)    │  │   Component     │  │  Components │ │
│  └─────────────────┘  └─────────────────┘  └─────────────┘ │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐                    ┌─────────────────┐ │
│  │  Data-Based     │                    │  Image-Based    │ │
│  │  Detection      │                    │  Detection      │ │
│  │  Module         │                    │  Module         │ │
│  │                 │                    │                 │ │
│  │ ┌─────────────┐ │                    │ ┌─────────────┐ │ │
│  │ │Input Forms  │ │                    │ │Image Upload │ │ │
│  │ └─────────────┘ │                    │ └─────────────┘ │ │
│  │ ┌─────────────┐ │                    │ ┌─────────────┐ │ │
│  │ │ML Model     │ │                    │ │CNN Model    │ │ │
│  │ │(Existing)   │ │                    │ │(Existing)   │ │ │
│  │ └─────────────┘ │                    │ └─────────────┘ │ │
│  │ ┌─────────────┐ │                    │ ┌─────────────┐ │ │
│  │ │Results      │ │                    │ │Results      │ │ │
│  │ │Display      │ │                    │ │Display      │ │ │
│  │ └─────────────┘ │                    │ └─────────────┘ │ │
│  └─────────────────┘                    └─────────────────┘ │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────┐ │
│  │   ChatBot       │  │  Latest News    │  │Team Members│ │
│  │   (Existing)    │  │  (Existing)     │  │ (Existing) │ │
│  └─────────────────┘  └─────────────────┘  └─────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### Component Architecture

The application will maintain the existing modular structure but enhance the user experience:

1. **Enhanced Home Page**: Redesigned to prominently feature both detection methods
2. **Method Selection Interface**: Clear visual distinction between data-based and image-based options
3. **Preserved Existing Modules**: All current functionality remains intact
4. **Improved Navigation**: Consistent navigation elements across all pages

## Components and Interfaces

### 1. Enhanced Home Page Component

**Purpose**: Provide clear method selection and information about both detection approaches

**Key Features**:
- Split-screen or card-based layout showing both detection methods
- Brief descriptions of each method's requirements and use cases
- Visual indicators (icons/images) for each method
- Direct navigation buttons to each detection method
- Preserved educational content about Alzheimer's disease

**Interface**:
```python
def enhanced_home_page():
    # Display banner and introduction
    # Show method selection cards/sections
    # Provide navigation to detection methods
    # Include educational content
```

### 2. Method Selection Cards

**Data-Based Detection Card**:
- Title: "Clinical Data Analysis"
- Description: "Predict using patient demographics, genetic information, and cognitive assessments"
- Requirements: "Age, education, MMSE scores, APOE genotype, etc."
- Button: "Start Data-Based Prediction"

**Image-Based Detection Card**:
- Title: "MRI Image Analysis" 
- Description: "Predict using brain MRI scans with deep learning"
- Requirements: "MRI brain scan image (JPG, PNG formats)"
- Button: "Start Image-Based Prediction"

### 3. Navigation Component

**Purpose**: Provide consistent navigation across all pages

**Features**:
- Home button/link on all pages
- Breadcrumb navigation showing current location
- Method switching capability
- Preserved sidebar navigation for existing features

### 4. Enhanced Results Display

**Common Result Interface**:
- Consistent styling across both methods
- Clear prediction display
- Confidence scores where available
- Option to try the other method
- Return to home functionality

## Data Models

### Existing Data Models (Preserved)

**Data-Based Prediction Input**:
```python
{
    "age": int,
    "gender": str,
    "education": int,
    "ethnicity": str,
    "race_category": str,
    "apoe_allele_type": str,
    "apoe_genotype": str,
    "imputed_genotype": bool,
    "mmse_score": int
}
```

**Image-Based Prediction Input**:
```python
{
    "image_file": UploadedFile,
    "image_format": str  # jpg, jpeg, png
}
```

**Prediction Output (Both Methods)**:
```python
{
    "prediction": str,
    "confidence": float,  # where available
    "method_used": str,   # "data" or "image"
    "timestamp": datetime
}
```

### New Navigation State Model

```python
{
    "current_page": str,
    "previous_page": str,
    "method_selected": str,  # "data", "image", or None
    "show_method_info": bool
}
```

## Error Handling

### Model Loading Errors
- **Data Model**: Display error message if `alzheimer_model.pkl` cannot be loaded
- **Image Model**: Display error message if `alzheimer_efficientnet_model.pth` cannot be loaded
- **Graceful Degradation**: Disable unavailable methods but keep the rest of the app functional

### Input Validation Errors
- **Data Method**: Validate all required fields, show specific error messages for invalid inputs
- **Image Method**: Validate file format, size, and image content
- **User Feedback**: Clear, actionable error messages with suggestions for correction

### Navigation Errors
- **Page Not Found**: Redirect to home page with appropriate message
- **State Management**: Handle browser back/forward navigation gracefully

## Testing Strategy

### Unit Testing
- **Model Loading**: Test both model loading functions independently
- **Input Validation**: Test validation functions for both data and image inputs
- **Prediction Functions**: Test prediction logic with mock data
- **Navigation Logic**: Test page routing and state management

### Integration Testing
- **End-to-End Workflows**: Test complete user journeys for both methods
- **Cross-Method Navigation**: Test switching between methods
- **Error Scenarios**: Test behavior when models fail to load or predictions fail

### User Interface Testing
- **Responsive Design**: Test on different screen sizes
- **Accessibility**: Ensure proper contrast, alt text, and keyboard navigation
- **Browser Compatibility**: Test on major browsers

### Performance Testing
- **Model Loading Time**: Measure and optimize initial load times
- **Prediction Speed**: Ensure predictions complete within acceptable timeframes
- **Image Processing**: Test with various image sizes and formats

## Implementation Approach

### Phase 1: Enhanced Home Page
1. Redesign home page with method selection cards
2. Add clear descriptions and visual elements for each method
3. Implement navigation to existing prediction pages
4. Preserve existing educational content

### Phase 2: Navigation Enhancement
1. Add consistent navigation elements to all pages
2. Implement breadcrumb navigation
3. Add "try other method" options on result pages
4. Ensure smooth transitions between pages

### Phase 3: UI/UX Improvements
1. Standardize styling across both prediction methods
2. Improve result display consistency
3. Add loading states and progress indicators
4. Enhance error messaging

### Phase 4: Testing and Optimization
1. Comprehensive testing of all user flows
2. Performance optimization
3. Accessibility improvements
4. Documentation updates

## File Structure Changes

The implementation will preserve the existing file structure while adding enhancements:

```
Alzheimers_Prediction_System-main/
├── streamlit_app.py (enhanced)
├── streamlit_pages/
│   ├── _home_page.py (redesigned)
│   ├── _predict_alzheimer.py (enhanced navigation)
│   ├── _predict_alzheimer_image.py (enhanced navigation)
│   ├── _navigation_component.py (new)
│   └── _method_selection.py (new)
├── assets/
│   ├── css/
│   │   └── styles.css (enhanced)
│   └── images/ (existing + new method icons)
├── model/ (existing)
├── Image_based_Alzehimer/ (existing)
└── config.py (enhanced with new constants)
```

This design maintains backward compatibility while significantly improving the user experience through better organization, clearer navigation, and a more intuitive interface for choosing between detection methods.