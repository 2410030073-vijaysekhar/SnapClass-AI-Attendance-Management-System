import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background-color: #F8FAFC !important;
                background-image:
                    radial-gradient(at 15% 15%, rgba(79, 70, 229, 0.12) 0px, transparent 50%),
                    radial-gradient(at 85% 20%, rgba(14, 165, 233, 0.12) 0px, transparent 48%),
                    radial-gradient(at 50% 90%, rgba(99, 102, 241, 0.08) 0px, transparent 55%) !important;
            }

            .stApp div[data-testid="stColumn"] {
                background: rgba(255, 255, 255, 0.92) !important;
                backdrop-filter: blur(12px) !important;
                padding: 2.35rem !important;
                border-radius: 24px !important;
                border: 1px solid rgba(226, 232, 240, 0.95) !important;
                box-shadow:
                    0 4px 6px -1px rgba(15, 23, 42, 0.03),
                    0 16px 36px -12px rgba(15, 23, 42, 0.08) !important;
                transition: transform 0.24s cubic-bezier(0.16, 1, 0.3, 1),
                            box-shadow 0.24s cubic-bezier(0.16, 1, 0.3, 1),
                            border-color 0.24s ease !important;
                animation: scFadeUp 0.4s cubic-bezier(0.16, 1, 0.3, 1) both;
            }

            .stApp div[data-testid="stColumn"]:hover {
                transform: translateY(-4px) !important;
                border-color: #A5B4FC !important;
                box-shadow:
                    0 10px 15px -3px rgba(79, 70, 229, 0.08),
                    0 24px 44px -12px rgba(79, 70, 229, 0.18) !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background-color: #F8FAFC !important;
                background-image:
                    radial-gradient(at 10% 0%, rgba(79, 70, 229, 0.06) 0px, transparent 45%),
                    radial-gradient(at 90% 5%, rgba(14, 165, 233, 0.06) 0px, transparent 40%) !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

            @keyframes scFadeUp {
                from {
                    opacity: 0;
                    transform: translateY(10px);
                }
                to {
                    opacity: 1;
                    transform: translateY(0);
                }
            }

            /* Hide Streamlit default chrome */
            #MainMenu, footer, header[data-testid="stHeader"] {
                visibility: hidden;
            }

            .block-container {
                padding-top: 2.5rem !important;
                padding-bottom: 3.25rem !important;
                max-width: 960px !important;
                animation: scFadeUp 0.32s cubic-bezier(0.16, 1, 0.3, 1);
            }

            html, body, p, label, input, textarea, [data-testid="stMarkdownContainer"] {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
                color: #0F172A;
            }

            h1 {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-size: 2.35rem !important;
                font-weight: 800 !important;
                line-height: 1.15 !important;
                letter-spacing: -0.03em !important;
                color: #0F172A !important;
                margin-bottom: 0.25rem !important;
            }

            h2 {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-size: 1.55rem !important;
                font-weight: 700 !important;
                line-height: 1.25 !important;
                letter-spacing: -0.02em !important;
                color: #0F172A !important;
                margin-bottom: 0.25rem !important;
            }

            h3, h4 {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-weight: 700 !important;
                color: #1E293B !important;
            }

            hr {
                border-color: #E2E8F0 !important;
                margin: 1.25rem 0 !important;
            }

            /* SaaS Buttons (scoped so camera/audio/dialog controls stay intact) */
            div.stButton > button {
                border-radius: 12px !important;
                padding: 0.62rem 1.25rem !important;
                font-family: 'Inter', sans-serif !important;
                font-weight: 600 !important;
                font-size: 0.92rem !important;
                transition: transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease, border-color 0.18s ease !important;
            }

            div.stButton > button:active {
                transform: scale(0.985) !important;
            }

            div.stButton > button[kind="primary"] {
                background: linear-gradient(135deg, #4F46E5 0%, #4338CA 100%) !important;
                color: #FFFFFF !important;
                border: none !important;
                box-shadow: 0 3px 10px rgba(79, 70, 229, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.18) !important;
            }

            div.stButton > button[kind="primary"] * {
                color: #FFFFFF !important;
            }

            div.stButton > button[kind="primary"]:hover {
                background: linear-gradient(135deg, #4338CA 0%, #3730A3 100%) !important;
                transform: translateY(-1px) !important;
                box-shadow: 0 8px 18px rgba(79, 70, 229, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
            }

            div.stButton > button[kind="secondary"] {
                background-color: #FFFFFF !important;
                color: #0F172A !important;
                border: 1px solid #CBD5E1 !important;
                box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05) !important;
            }

            div.stButton > button[kind="secondary"]:hover {
                background-color: #F8FAFC !important;
                border-color: #94A3B8 !important;
                transform: translateY(-1px) !important;
                box-shadow: 0 4px 10px rgba(15, 23, 42, 0.07) !important;
            }

            div.stButton > button[kind="tertiary"] {
                background-color: #F1F5F9 !important;
                color: #334155 !important;
                border: 1px solid #E2E8F0 !important;
            }

            div.stButton > button[kind="tertiary"]:hover {
                background-color: #E2E8F0 !important;
                color: #0F172A !important;
                transform: translateY(-1px) !important;
            }

            div.stButton > button:disabled {
                opacity: 0.45 !important;
                transform: none !important;
                box-shadow: none !important;
            }

            /* Inputs, Selectboxes & Uploader */
            [data-testid="stTextInput"] [data-baseweb="input"],
            [data-testid="stTextInput"] [data-baseweb="base-input"] {
                background-color: #FFFFFF !important;
                border-color: #CBD5E1 !important;
                border-radius: 10px !important;
            }

            [data-testid="stTextInput"] input {
                background-color: #FFFFFF !important;
                color: #0F172A !important;
                -webkit-text-fill-color: #0F172A !important;
                caret-color: #4F46E5 !important;
                padding: 0.55rem 0.75rem !important;
            }

            [data-testid="stTextInput"] input::placeholder {
                color: #94A3B8 !important;
                -webkit-text-fill-color: #94A3B8 !important;
                opacity: 1 !important;
            }

            [data-testid="stTextInput"] input:-webkit-autofill,
            [data-testid="stTextInput"] input:-webkit-autofill:hover,
            [data-testid="stTextInput"] input:-webkit-autofill:focus {
                -webkit-box-shadow: 0 0 0 1000px #FFFFFF inset !important;
                -webkit-text-fill-color: #0F172A !important;
                caret-color: #4F46E5 !important;
            }

            [data-testid="stTextInput"] [data-baseweb="input"]:focus-within {
                border-color: #4F46E5 !important;
                box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.15) !important;
            }

            [data-testid="stTextInput"] button {
                background-color: transparent !important;
                color: #475569 !important;
            }

            [data-testid="stSelectbox"] > div > div,
            [data-testid="stSelectbox"] [data-baseweb="select"] > div {
                background-color: #FFFFFF !important;
                border: 1px solid #CBD5E1 !important;
                border-radius: 10px !important;
                color: #0F172A !important;
            }

            [data-testid="stSelectbox"] * {
                color: #0F172A !important;
            }

            div[data-baseweb="popover"],
            div[data-baseweb="popover"] ul {
                background-color: #FFFFFF !important;
                color: #0F172A !important;
                border-radius: 10px !important;
            }

            [data-testid="stFileUploaderDropzone"] {
                background-color: #F8FAFC !important;
                border: 1.5px dashed #CBD5E1 !important;
                border-radius: 14px !important;
                color: #0F172A !important;
                transition: border-color 0.18s ease, background-color 0.18s ease !important;
            }

            [data-testid="stFileUploaderDropzone"]:hover {
                background-color: #EEF2FF !important;
                border-color: #4F46E5 !important;
            }

            /* Cards, Containers, Alerts, Toasts, Dialogs & Media */
            [data-testid="stVerticalBlockBorderWrapper"] {
                background-color: #FFFFFF !important;
                border-radius: 18px !important;
                border-color: #E2E8F0 !important;
                box-shadow: 0 4px 16px -4px rgba(15, 23, 42, 0.06) !important;
            }

            [data-testid="stDataFrame"] {
                border: 1px solid #E2E8F0 !important;
                border-radius: 14px !important;
                overflow: hidden !important;
                background: #FFFFFF !important;
                box-shadow: 0 2px 10px -2px rgba(15, 23, 42, 0.04) !important;
            }

            [data-testid="stCameraInput"], [data-testid="stAudioInput"] {
                background: #FFFFFF !important;
                padding: 0.85rem !important;
                border-radius: 16px !important;
                border: 1px solid #E2E8F0 !important;
                box-shadow: 0 2px 10px -2px rgba(15, 23, 42, 0.04) !important;
            }

            [data-testid="stCameraInput"] video,
            [data-testid="stCameraInput"] img,
            [data-testid="stImage"] img {
                border-radius: 12px !important;
            }

            [data-testid="stAlert"] {
                border-radius: 12px !important;
                border: 1px solid rgba(15, 23, 42, 0.08) !important;
                color: #0F172A !important;
            }

            [data-testid="stToast"] {
                background-color: #FFFFFF !important;
                color: #0F172A !important;
                border: 1px solid #E2E8F0 !important;
                border-left: 4px solid #4F46E5 !important;
                border-radius: 12px !important;
                box-shadow: 0 12px 28px -6px rgba(15, 23, 42, 0.16) !important;
            }

            [data-testid="stToast"] * {
                color: #0F172A !important;
            }

            div[role="dialog"] {
                background-color: #FFFFFF !important;
                color: #0F172A !important;
                border-radius: 20px !important;
                border: 1px solid #E2E8F0 !important;
                box-shadow: 0 24px 48px -12px rgba(15, 23, 42, 0.18) !important;
            }

            /* Subtle scrollbar */
            ::-webkit-scrollbar {
                width: 8px;
                height: 8px;
            }
            ::-webkit-scrollbar-thumb {
                background: #CBD5E1;
                border-radius: 999px;
            }
            ::-webkit-scrollbar-thumb:hover {
                background: #94A3B8;
            }
        </style>
    """, unsafe_allow_html=True)
