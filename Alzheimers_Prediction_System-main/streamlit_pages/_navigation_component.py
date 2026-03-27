"""
Enhanced Navigation Component for Unified Alzheimer's Detection System

This module provides consistent navigation elements across all pages including:
- Breadcrumb navigation
- Method switching capabilities
- Home navigation buttons
- Consistent styling and user experience

Requirements: 4.1, 4.2, 4.3
"""

import streamlit as st
from typing import Optional, List, Dict
from config import (
    NAVIGATION_PAGES, DETECTION_METHODS, BREADCRUMB_SEPARATOR, 
    METHOD_SWITCH_COLUMNS, RESULTS_NAV_COLUMNS, NAVIGATION_SESSION_KEY, 
    NAVIGATION_TARGET_KEY, DEFAULT_PAGE
)


class NavigationComponent:
    """Enhanced navigation component for the unified Alzheimer's detection system."""
    
    def __init__(self):
        """Initialize the navigation component."""
        self.pages = NAVIGATION_PAGES
        self.detection_methods = DETECTION_METHODS
    
    def render_breadcrumb_navigation(self, current_page: str, custom_breadcrumb: Optional[List[Dict]] = None):
        """
        Render breadcrumb navigation showing current location.
        
        Args:
            current_page: The current page identifier
            custom_breadcrumb: Optional custom breadcrumb path
        """
        if custom_breadcrumb:
            breadcrumb_items = custom_breadcrumb
        else:
            # Default breadcrumb based on current page
            if current_page == "Home":
                breadcrumb_items = [{"title": "Home", "icon": "🏠"}]
            elif current_page in ["Predict Alzheimer's (Data)", "Predict Alzheimer's (Image)"]:
                breadcrumb_items = [
                    {"title": "Home", "icon": "🏠", "link": "Home"},
                    {"title": self.pages[current_page]["title"], "icon": self.pages[current_page]["icon"]}
                ]
            else:
                breadcrumb_items = [
                    {"title": "Home", "icon": "🏠", "link": "Home"},
                    {"title": self.pages.get(current_page, {}).get("title", current_page), 
                     "icon": self.pages.get(current_page, {}).get("icon", "📄")}
                ]
        
        # Render breadcrumb
        breadcrumb_html = self._generate_breadcrumb_html(breadcrumb_items)
        st.markdown(breadcrumb_html, unsafe_allow_html=True)
    
    def _generate_breadcrumb_html(self, breadcrumb_items: List[Dict]) -> str:
        """Generate HTML for breadcrumb navigation."""
        breadcrumb_parts = []
        
        for i, item in enumerate(breadcrumb_items):
            icon = item.get("icon", "")
            title = item.get("title", "")
            
            if i == len(breadcrumb_items) - 1:  # Current page (last item)
                breadcrumb_parts.append(f'<span class="breadcrumb-current">{icon} {title}</span>')
            else:  # Clickable items
                if "link" in item:
                    # Note: In Streamlit, we can't directly navigate via HTML links
                    # This is more for visual indication - actual navigation handled by sidebar
                    breadcrumb_parts.append(f'<span class="breadcrumb-link">{icon} {title}</span>')
                else:
                    breadcrumb_parts.append(f'<span class="breadcrumb-item">{icon} {title}</span>')
        
        breadcrumb_html = f"""
        <div class="breadcrumb-container">
            {f' <span class="breadcrumb-separator">{BREADCRUMB_SEPARATOR}</span> '.join(breadcrumb_parts)}
        </div>
        """
        
        return breadcrumb_html
    
    def render_method_switching_buttons(self, current_method: Optional[str] = None, show_home: bool = True):
        """
        Render method switching buttons for easy navigation between detection methods.
        
        Args:
            current_method: Current detection method ("data" or "image")
            show_home: Whether to show the home button
        """
        cols = st.columns(METHOD_SWITCH_COLUMNS)
        col1, col2, col3 = cols[0], cols[1], cols[2]
        
        with col1:
            if show_home:
                home_info = self.pages["Home"]
                if st.button(f"{home_info['icon']} {home_info['title']}", key="nav_home", help="Return to home page"):
                    st.session_state[NAVIGATION_TARGET_KEY] = "Home"
                    st.rerun()
        
        with col2:
            if current_method != "data":
                data_method = self.detection_methods["data"]
                if st.button(f"{data_method['icon']} Data Detection", key="nav_data", help="Switch to data-based detection"):
                    st.session_state[NAVIGATION_TARGET_KEY] = data_method["page"]
                    st.rerun()
        
        with col3:
            if current_method != "image":
                image_method = self.detection_methods["image"]
                if st.button(f"{image_method['icon']} Image Detection", key="nav_image", help="Switch to image-based detection"):
                    st.session_state[NAVIGATION_TARGET_KEY] = image_method["page"]
                    st.rerun()
    
    def render_results_navigation(self, current_method: str):
        """
        Render navigation options after prediction results are displayed.
        
        Args:
            current_method: The method that was just used ("data" or "image")
        """
        st.markdown("---")
        st.subheader("What would you like to do next?")
        
        cols = st.columns(RESULTS_NAV_COLUMNS)
        col1, col2, col3 = cols[0], cols[1], cols[2]
        
        with col1:
            if st.button("🔄 Try Again", key="nav_try_again", help="Make another prediction with the same method"):
                # Clear any prediction results from session state
                if "prediction_result" in st.session_state:
                    del st.session_state.prediction_result
                st.rerun()
        
        with col2:
            other_method = "image" if current_method == "data" else "data"
            other_method_info = self.detection_methods[other_method]
            
            if st.button(f"{other_method_info['icon']} Try {other_method_info['name']}", 
                        key="nav_try_other", 
                        help=f"Switch to {other_method_info['name'].lower()}"):
                st.session_state[NAVIGATION_TARGET_KEY] = other_method_info["page"]
                st.rerun()
        
        with col3:
            home_info = self.pages["Home"]
            if st.button(f"{home_info['icon']} Back to {home_info['title']}", key="nav_results_home", help="Return to home page"):
                st.session_state[NAVIGATION_TARGET_KEY] = "Home"
                st.rerun()
    
    def render_page_header(self, page_title: str, page_description: Optional[str] = None):
        """
        Render a consistent page header with title and optional description.
        
        Args:
            page_title: The title of the current page
            page_description: Optional description text
        """
        st.title(page_title)
        if page_description:
            st.markdown(f"*{page_description}*")
        st.markdown("---")
    
    def get_navigation_css(self) -> str:
        """
        Get CSS styles for navigation components.
        
        Returns:
            CSS string for navigation styling
        """
        return """
        <style>
        .breadcrumb-container {
            background-color: rgba(255, 255, 255, 0.1);
            padding: 10px 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            font-size: 14px;
            color: #ffffff;
        }
        
        .breadcrumb-item, .breadcrumb-link {
            color: #ffffff99;
        }
        
        .breadcrumb-current {
            color: #ffffff;
            font-weight: bold;
        }
        
        .breadcrumb-separator {
            color: #ffffff66;
            margin: 0 8px;
        }
        
        .nav-button-container {
            display: flex;
            gap: 10px;
            margin: 20px 0;
            justify-content: center;
        }
        
        .method-switch-container {
            background-color: rgba(255, 255, 255, 0.05);
            padding: 15px;
            border-radius: 10px;
            margin: 20px 0;
        }
        
        .results-navigation {
            background-color: rgba(255, 255, 255, 0.08);
            padding: 20px;
            border-radius: 10px;
            margin-top: 30px;
            text-align: center;
        }
        </style>
        """
    
    def handle_navigation_state(self):
        """
        Handle navigation state management for seamless page transitions.
        This should be called at the beginning of each page to check for navigation targets.
        """
        if NAVIGATION_TARGET_KEY in st.session_state and st.session_state[NAVIGATION_TARGET_KEY]:
            target = st.session_state[NAVIGATION_TARGET_KEY]
            st.session_state[NAVIGATION_TARGET_KEY] = None
            
            # Update the app mode to reflect the navigation
            if target in self.pages:
                st.session_state[NAVIGATION_SESSION_KEY] = target
                return target
        
        return None


# Convenience functions for easy import and use
def render_breadcrumb(current_page: str, custom_breadcrumb: Optional[List[Dict]] = None):
    """Convenience function to render breadcrumb navigation."""
    nav = NavigationComponent()
    nav.render_breadcrumb_navigation(current_page, custom_breadcrumb)


def render_method_switcher(current_method: Optional[str] = None, show_home: bool = True):
    """Convenience function to render method switching buttons."""
    nav = NavigationComponent()
    nav.render_method_switching_buttons(current_method, show_home)


def render_results_nav(current_method: str):
    """Convenience function to render results navigation."""
    nav = NavigationComponent()
    nav.render_results_navigation(current_method)


def render_page_header(page_title: str, page_description: Optional[str] = None):
    """Convenience function to render page header."""
    nav = NavigationComponent()
    nav.render_page_header(page_title, page_description)


def inject_navigation_css():
    """Convenience function to inject navigation CSS."""
    nav = NavigationComponent()
    st.markdown(nav.get_navigation_css(), unsafe_allow_html=True)