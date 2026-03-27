import streamlit as st

# PAGE CONFIG
try:
    CSS = open("assets/css/styles.css", 'r', encoding='utf-8').read()
except (FileNotFoundError, UnicodeDecodeError):
    # Fallback CSS if file is not found or has encoding issues
    CSS = """
    /* Fallback CSS styles */
    .stApp {
        background-color: #0e1117;
    }
    """

# ASSETS
BACKGROUND = "assets/images/bg.webp"
BANNER = "assets/images/banner.webp"
DEFAULT_IMAGE = "assets/images/default.webp"
SIDE_BANNER = "assets/images/side_banner.webp"
EMOJI = "assets/images/emo.webp"

# PREDICTION PAGE OPTIONS
APOE_CATEGORIES = [
    'APOE Genotype_2,2', 'APOE Genotype_2,3', 'APOE Genotype_2,4',
    'APOE Genotype_3,3', 'APOE Genotype_3,4', 'APOE Genotype_4,4'
]

PTHETHCAT_CATEGORIES = [
    'PTETHCAT_Hisp/Latino', 'PTETHCAT_Not Hisp/Latino', 'PTETHCAT_Unknown'
]

IMPUTED_CATEGORIES = ['imputed_genotype_True', 'imputed_genotype_False']
PTRACCAT_CATEGORIES = ['PTRACCAT_Asian', 'PTRACCAT_Black', 'PTRACCAT_White']
PTGENDER_CATEGORIES = ['PTGENDER_Female', 'PTGENDER_Male']
APOE4_CATEGORIES = ['APOE4_0', 'APOE4_1', 'APOE4_2']

ABBREVIATION = {
    "AD": "Alzheimer's Disease",
    "LMCI": "Late Mild Cognitive Impairment",
    "CN": "Cognitively Normal"
}

CONDITION_DESCRIPTION = {
    "AD": (
        "This indicates that the individual's data aligns with characteristics commonly associated with "
        "Alzheimer's disease. Alzheimer's disease is a progressive neurodegenerative disorder that affects "
        "memory and cognitive functions."
    ),
    "LMCI": (
        "This suggests that the individual is in a stage of mild cognitive impairment that is progressing "
        "towards Alzheimer's disease. Mild Cognitive Impairment is a transitional state between normal "
        "cognitive changes of aging and more significant cognitive decline."
    ),
    "CN": (
        "This suggests that the individual has normal cognitive functioning without significant impairments. "
        "This group serves as a control for comparison in Alzheimer's research."
    )
}

# NEWS PAGE
NEWS_API_KEY = ""
KEYWORD = "alzheimer"

# CHATBOT PAGE
HF_EMAIL = ""
HF_PASS = ""
BASE_PROMPT = ""

# NAVIGATION CONSTANTS
NAVIGATION_PAGES = {
    "Home": {"title": "Home", "icon": "🏠", "description": "Main page with method selection"},
    "Predict Alzheimer's (Data)": {"title": "Data-Based Detection", "icon": "📊",
                                   "description": "Predict using clinical and demographic data"},
    "Predict Alzheimer's (Image)": {"title": "Image-Based Detection", "icon": "🧠",
                                    "description": "Predict using brain MRI scans"},
    "ChatBot": {"title": "ChatBot", "icon": "💬", "description": "Interactive AI assistant"},
    "Latest News": {"title": "Latest News", "icon": "📰", "description": "Latest Alzheimer's research news"},
    "Team Members": {"title": "Team Members", "icon": "👥", "description": "Meet our development team"}
}

# METHOD SWITCHING CONSTANTS
DETECTION_METHODS = {
    "data": {
        "name": "Data-Based Detection",
        "icon": "📊",
        "page": "Predict Alzheimer's (Data)",
        "description": "Clinical data analysis using patient demographics and assessments"
    },
    "image": {
        "name": "Image-Based Detection",
        "icon": "🧠",
        "page": "Predict Alzheimer's (Image)",
        "description": "MRI brain scan analysis using deep learning"
    }
}

# ROUTING CONSTANTS
SIDEBAR_OPTIONS = [
    "Home",
    "Predict Alzheimer's (Data)",
    "Predict Alzheimer's (Image)",
    "ChatBot",
    "Latest News",
    "Team Members"
]

PAGE_ROUTES = {
    "Home": "home_page",
    "Predict Alzheimer's (Data)": "prediction_page",
    "Predict Alzheimer's (Image)": "prediction_page_image",
    "ChatBot": "chat_bot",
    "Latest News": "news_page",
    "Team Members": "team_members"
}

# NAVIGATION STATE CONSTANTS
DEFAULT_PAGE = "Home"
NAVIGATION_SESSION_KEY = "app_mode"
NAVIGATION_TARGET_KEY = "navigation_target"

# UI ENHANCEMENT CONSTANTS
BREADCRUMB_SEPARATOR = "›"
METHOD_SWITCH_COLUMNS = 3
RESULTS_NAV_COLUMNS = 3

# PERFORMANCE CONSTANTS
CACHE_TTL = 300  # 5 minutes
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# TEAM MEMBERS PAGE (✔ Corrected)
TEAM_MEMBERS = [
    {
        "name": "Harsh Gupta",
        "role": "Developer",
        "links": ["https://www.linkedin.com/in/h-a-r-s-h/", "https://github.com/arpy8"]
    },
    {
        "name": "Haris Ali",
        "role": "Developer",
        "links": ["https://www.linkedin.com/in/haris-ali-3b4316251/", "https://github.com/adityabhardwajjj"]
    },
    {
        "name": "Ghanshyam Kumar",
        "role": "Developer",
        "links": ["https://www.linkedin.com/in/ghanshyam-kumar-969364261/", "https://github.com/HarshitJainn"]
    },
    {
        "name": "Jaspreet Singh",
        "role": "Developer",
        "links": ["https://www.linkedin.com/in/jaspreet-singh-67405132b/", "https://github.com/siddharth-mohril"]
    }
]
