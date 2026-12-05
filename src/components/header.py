import streamlit as st


def _brand_svg(size=48):
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<defs><linearGradient id="scGrad" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#4F46E5"/><stop offset="100%" stop-color="#0EA5E9"/>'
        '</linearGradient></defs>'
        '<rect width="64" height="64" rx="16" fill="url(#scGrad)"/>'
        '<path d="M18 24V19C18 17.8954 18.8954 17 20 17H25" stroke="white" stroke-width="3.5" stroke-linecap="round"/>'
        '<path d="M46 24V19C46 17.8954 45.1046 17 44 17H39" stroke="white" stroke-width="3.5" stroke-linecap="round"/>'
        '<path d="M18 40V45C18 46.1046 18.8954 47 20 47H25" stroke="white" stroke-width="3.5" stroke-linecap="round"/>'
        '<path d="M46 40V45C46 46.1046 45.1046 47 44 47H39" stroke="white" stroke-width="3.5" stroke-linecap="round"/>'
        '<circle cx="32" cy="29" r="6" fill="white"/>'
        '<path d="M23 42C24.8 37.8 28.1 36 32 36C35.9 36 39.2 37.8 41 42" stroke="white" stroke-width="3.5" stroke-linecap="round"/>'
        '</svg>'
    )


def header_home():
    logo = _brand_svg(64)
    html = (
        '<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin:0.5rem 0 2.25rem 0; text-align:center;">'
        f'<div style="margin-bottom:0.85rem; filter:drop-shadow(0 8px 18px rgba(79,70,229,0.25));">{logo}</div>'
        '<div style="font-family:\'Plus Jakarta Sans\',sans-serif; font-size:2.4rem; font-weight:800; letter-spacing:-0.03em; color:#0F172A; line-height:1.1;">SnapClass</div>'
        '<div style="margin-top:0.4rem; font-size:0.98rem; color:#475569; font-weight:500;">AI-Powered Face &amp; Voice Classroom Attendance</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def header_dashboard():
    logo = _brand_svg(44)
    html = (
        '<div style="display:flex; align-items:center; gap:12px;">'
        f'<div style="flex-shrink:0; filter:drop-shadow(0 4px 10px rgba(79,70,229,0.2));">{logo}</div>'
        '<div>'
        '<div style="font-family:\'Plus Jakarta Sans\',sans-serif; font-size:1.45rem; font-weight:800; letter-spacing:-0.02em; color:#0F172A; line-height:1.1;">SnapClass</div>'
        '<div style="font-size:0.78rem; color:#4F46E5; font-weight:600; letter-spacing:0.02em;">SMART ATTENDANCE</div>'
        '</div>'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)
