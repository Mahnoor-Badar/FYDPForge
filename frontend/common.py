
import streamlit as st


def apply_theme():

    st.markdown("""
    <style>

    :root {
        --primary-color: #8B5CF6;
        --background-color: #101426;
        --secondary-background-color: #202A43;
        --text-color: #F8FAFC;
    }

    /* MAIN APPLICATION */
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background-color: #101426 !important;
        color: #F8FAFC !important;
    }

    /* SIDEBAR BACKGROUND */
    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #171F35 0%,
            #202A43 100%
        ) !important;
        border-right: 1px solid #34415F !important;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    /* SIDEBAR NAVIGATION */
    [data-testid="stSidebarNav"] {
        padding: 12px 10px !important;
    }

    [data-testid="stSidebarNav"] ul {
        gap: 7px !important;
    }

    [data-testid="stSidebarNavLink"] {
        background: transparent !important;
        border-radius: 11px !important;
        padding: 12px 14px !important;
        margin: 3px 0 !important;
        border: 1px solid transparent !important;
        transition: all 0.2s ease !important;
    }

    [data-testid="stSidebarNavLink"]:hover {
        background: #34415F !important;
        border: 1px solid #526487 !important;
        transform: translateX(3px);
    }

    [data-testid="stSidebarNavLink"][aria-current="page"] {
        background: linear-gradient(
            100deg,
            #704BC4,
            #245B80
        ) !important;
        border: 1px solid #8B5CF6 !important;
        box-shadow: 0 4px 12px rgba(139, 92, 246, 0.2);
    }

    [data-testid="stSidebarNavLink"] span {
        color: #F8FAFC !important;
        font-size: 14px !important;
        font-weight: 600 !important;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: #F8FAFC !important;
        font-size: 14px !important;
    }

    /* HEADINGS AND TEXT */
    h1, h2, h3, h4, h5, h6 {
        color: #A78BFA !important;
    }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        color: #F8FAFC !important;
    }

    label {
        color: #F8FAFC !important;
    }

    [data-testid="stCaptionContainer"] {
        color: #A7B0C4 !important;
    }

    /* CARDS AND METRICS */
    [data-testid="stMetric"],
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(
            145deg,
            #2B3858,
            #25324F
        ) !important;
        border: 1px solid #34415F !important;
        border-radius: 14px !important;
        padding: 18px;
        box-shadow: 0 8px 22px rgba(0, 0, 0, 0.25);
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricDelta"] {
        color: #F8FAFC !important;
    }

    /* BUTTONS */
    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(
            90deg,
            #8B5CF6,
            #22D3EE
        ) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 10px 20px;
        font-weight: bold;
        transition: all 0.2s ease;
    }

    .stButton > button p,
    .stDownloadButton > button p {
        color: #FFFFFF !important;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        border: 1px solid #A78BFA !important;
        transform: translateY(-2px);
    }

    /* TEXT INPUTS */
    .stTextInput input,
    .stTextArea textarea,
    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea {
        background-color: #263552 !important;
        color: #F8FAFC !important;
        -webkit-text-fill-color: #F8FAFC !important;
        border: 1px solid #526487 !important;
        border-radius: 10px !important;
    }

    input::placeholder,
    textarea::placeholder {
        color: #A7B0C4 !important;
        -webkit-text-fill-color: #A7B0C4 !important;
    }

    /* SELECT BOXES AND MULTISELECT */
    .stSelectbox [data-baseweb="select"],
    .stMultiSelect [data-baseweb="select"] {
        background-color: #263552 !important;
        border: 1px solid #526487 !important;
        border-radius: 10px !important;
    }

    .stSelectbox [data-baseweb="select"] *,
    .stMultiSelect [data-baseweb="select"] * {
        color: #F8FAFC !important;
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"] {
        background-color: #202A43 !important;
        border: 1px solid #526487 !important;
    }

    [role="option"] {
        background-color: #202A43 !important;
        color: #F8FAFC !important;
    }

    [role="option"]:hover,
    [aria-selected="true"] {
        background-color: #34415F !important;
        color: #FFFFFF !important;
    }

    [data-baseweb="popover"] input {
        background-color: #263552 !important;
        color: #F8FAFC !important;
        -webkit-text-fill-color: #F8FAFC !important;
    }

    /* ALERTS */
    [data-testid="stAlert"] {
        background: #202A43 !important;
        border: 1px solid #526487 !important;
        border-radius: 12px !important;
        color: #F8FAFC !important;
    }

    [data-testid="stAlert"] > div {
        background: transparent !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span {
        color: #F8FAFC !important;
        -webkit-text-fill-color: #F8FAFC !important;
    }

    /* EXPANDERS */
    [data-testid="stExpander"] {
        background-color: #263552 !important;
        border: 1px solid #526487 !important;
        border-radius: 12px !important;
    }

    [data-testid="stExpander"] summary {
        color: #F8FAFC !important;
    }

    /* PROGRESS BAR */
    [data-testid="stProgress"] {
        background-color: #263552 !important;
        border-radius: 10px !important;
    }

    [data-testid="stProgress"] > div > div {
        background-color: #8B5CF6 !important;
    }

    /* DIVIDERS */
    hr {
        border-color: #34415F !important;
        opacity: 0.8;
    }

    /* CHECKBOXES AND RADIO */
    [data-testid="stCheckbox"] label,
    [data-testid="stRadio"] label {
        color: #F8FAFC !important;
    }

    /* TABLES */
    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        color: #F8FAFC !important;
    }

    /* FILE UPLOADER */
    [data-testid="stFileUploader"] {
        background-color: #202A43 !important;
        border: 1px dashed #526487 !important;
        border-radius: 12px !important;
        padding: 15px;
    }

    [data-testid="stFileUploader"] section {
        background-color: #263552 !important;
    }

    [data-testid="stFileUploader"] p {
        color: #F8FAFC !important;
    }

    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle):
    st.title(title)
    st.caption(subtitle)
    st.divider()
