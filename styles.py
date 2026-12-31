import streamlit as st


def apply_styles():

    st.markdown("""
    <style>

    /* Main Application */
    .stApp {
        background: #09090b;
        color: #f4f4f5;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Main Content */
    .block-container {
        max-width: 1250px;
        padding-top: 2.5rem;
        padding-bottom: 2rem;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #09090b,
            #18181b,
            #1e1235
        );
        border-right: 1px solid #27272a;
    }

    [data-testid="stSidebar"] h1 {
        color: #a78bfa !important;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #e4e4e7;
    }

    /* Navigation */
    [data-testid="stSidebar"] .stRadio
    [role="radiogroup"] {
        gap: 8px;
    }

    [data-testid="stSidebar"] .stRadio
    [role="radiogroup"] label {
        padding: 10px;
        border-radius: 10px;
        transition: background 0.2s ease;
    }

    [data-testid="stSidebar"] .stRadio
    [role="radiogroup"] label:hover {
        background: #31204d;
    }

    /* Headings */
    h1 {
        color: #a78bfa !important;
        font-weight: 800;
        letter-spacing: -0.5px;
    }

    h2, h3 {
        color: #f4f4f5 !important;
        font-weight: 650;
    }

    /* Dashboard Cards */
    [data-testid="stMetric"] {
        background: #18181b;
        border: 1px solid #3f3f46;
        border-radius: 18px;
        padding: 20px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.35);
    }

    [data-testid="stMetricValue"] {
        color: #a78bfa;
        font-weight: 800;
    }

    [data-testid="stMetricLabel"] {
        color: #d4d4d8;
    }

    /* Containers */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 16px;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button,
    .stFormSubmitButton > button {
        background: linear-gradient(
            135deg,
            #7c3aed,
            #2563eb
        );
        color: #ffffff !important;
        border: none;
        border-radius: 12px;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button p,
    .stDownloadButton > button p,
    .stFormSubmitButton > button p {
        color: #ffffff !important;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover,
    .stFormSubmitButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 0 20px rgba(139,92,246,0.45);
    }

    /* Input Fields */
    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background: #18181b;
        color: #f4f4f5;
        border-radius: 10px;
    }

    /* Forms */
    [data-testid="stForm"] {
        background: #18181b;
        border: 1px solid #3f3f46;
        border-radius: 18px;
        padding: 22px;
    }

    /* Chat Messages */
    [data-testid="stChatMessage"] {
        background: #18181b;
        border: 1px solid #3f3f46;
        border-radius: 16px;
        padding: 15px;
        margin-bottom: 10px;
    }

    /* Progress Bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(
            90deg,
            #8b5cf6,
            #3b82f6
        );
    }

    /* Header */
    [data-testid="stHeader"] {
        background: #09090b;
    }

    /* Dividers */
    hr {
        border-color: #27272a;
    }

    /* Mobile Responsive Design */
    @media screen and (max-width: 768px) {

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
            padding-top: 2rem;
        }

        h1 {
            font-size: 1.8rem !important;
        }

        h2 {
            font-size: 1.4rem !important;
        }

        h3 {
            font-size: 1.15rem !important;
        }

        [data-testid="stMetric"] {
            padding: 14px;
        }

        [data-testid="stMetricValue"] {
            font-size: 1.6rem;
        }

        [data-testid="stForm"] {
            padding: 12px;
        }

        .stButton > button,
        .stFormSubmitButton > button,
        .stDownloadButton > button {
            width: 100%;
        }
    }

    </style>
    """, unsafe_allow_html=True)