
import streamlit as st


def apply_theme():

    st.markdown("""
    <style>

    /* =====================================
       GLOBAL APPLICATION THEME
    ===================================== */

    :root {
        --primary-color: #8B5CF6;
        --background-color: #101426;
        --secondary-background-color: #202A43;
        --text-color: #F8FAFC;
    }

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background-color: #101426 !important;
        color: #F8FAFC !important;
    }

    /* =====================================
       SIDEBAR
    ===================================== */

    [data-testid="stSidebar"] {
        background-color: #171F35 !important;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {
        color: #F8FAFC;
    }

    /* =====================================
       HEADINGS AND TEXT
    ===================================== */

    h1, h2, h3, h4, h5, h6 {
        color: #A78BFA !important;
    }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        color: #F8FAFC;
    }

    label {
        color: #F8FAFC !important;
    }

    [data-testid="stCaptionContainer"] {
        color: #A7B0C4 !important;
    }

    /* =====================================
       CARDS AND METRICS
    ===================================== */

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

    /* =====================================
       BUTTONS
    ===================================== */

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

    /* =====================================
       TEXT INPUTS
    ===================================== */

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

    /* =====================================
       SELECT BOXES AND MULTISELECT
    ===================================== */

/* =====================================
   SELECT BOXES AND MULTISELECT
===================================== */

/* Closed dropdown */
.stSelectbox [data-baseweb="select"],
.stMultiSelect [data-baseweb="select"] {
    background-color: #263552 !important;
    border: 1px solid #526487 !important;
    border-radius: 10px !important;
}

/* Selected value */
.stSelectbox [data-baseweb="select"] *,
.stMultiSelect [data-baseweb="select"] * {
    color: #F8FAFC !important;
}

/* Dropdown popup background */
[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
    background-color: #202A43 !important;
    border: 1px solid #526487 !important;
}

/* Individual dropdown options */
[role="option"] {
    background-color: #202A43 !important;
    color: #F8FAFC !important;
}

/* Text inside dropdown options */
[role="option"] *,
[data-baseweb="menu"] * {
    color: #F8FAFC !important;
}

/* Hover effect */
[role="option"]:hover {
    background-color: #34415F !important;
    color: #FFFFFF !important;
}

/* Selected option */
[aria-selected="true"] {
    background-color: #34415F !important;
    color: #FFFFFF !important;
}

/* Dropdown search field */
[data-baseweb="popover"] input {
    background-color: #263552 !important;
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
}

/* Dropdown placeholder */
[data-baseweb="popover"] input::placeholder {
    color: #A7B0C4 !important;
    -webkit-text-fill-color: #A7B0C4 !important;
}


   /* =====================================
   ALERTS - INFO, SUCCESS, WARNING, ERROR
===================================== */

[data-testid="stAlert"] {
    background: #202A43 !important;
    background-color: #202A43 !important;
    border: 1px solid #526487 !important;
    border-radius: 12px !important;
    color: #F8FAFC !important;
}

/* Remove unwanted light backgrounds inside alerts */
[data-testid="stAlert"] > div {
    background: transparent !important;
}

/* Alert text */
[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
}

    /* =====================================
       EXPANDERS
    ===================================== */

    [data-testid="stExpander"] {
        background-color: #263552 !important;
        border: 1px solid #526487 !important;
        border-radius: 12px !important;
    }

    [data-testid="stExpander"] summary {
        color: #F8FAFC !important;
    }

    /* =====================================
       PROGRESS BAR
    ===================================== */

    [data-testid="stProgress"] {
        background-color: #263552 !important;
        border-radius: 10px !important;
    }

    [data-testid="stProgress"] > div > div {
        background-color: #8B5CF6 !important;
    }

    /* =====================================
       DIVIDERS
    ===================================== */

    hr {
        border-color: #34415F !important;
        opacity: 0.8;
    }

    /* =====================================
       CHECKBOXES AND RADIO BUTTONS
    ===================================== */

    [data-testid="stCheckbox"] label,
    [data-testid="stRadio"] label {
        color: #F8FAFC !important;
    }

    /* =====================================
       DATAFRAMES AND TABLES
    ===================================== */

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        color: #F8FAFC !important;
    }

    /* =====================================
       FILE UPLOADER
    ===================================== */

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
