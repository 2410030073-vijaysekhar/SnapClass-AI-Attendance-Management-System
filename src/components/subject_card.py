import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    rate_badge = ""
    if stats:
        stat_dict = {label: value for _, label, value in stats}
        if "Total" in stat_dict and "Attended" in stat_dict:
            total = stat_dict["Total"]
            attended = stat_dict["Attended"]
            if total > 0:
                pct = round((attended / total) * 100)
                if pct >= 75:
                    bg, fg = "#ECFDF5", "#059669"
                elif pct >= 50:
                    bg, fg = "#FFFBEB", "#D97706"
                else:
                    bg, fg = "#FFF1F2", "#E11D48"
                rate_badge = (
                    f'<span style="background:{bg}; color:{fg}; padding:4px 10px; '
                    f'border-radius:999px; font-size:0.78rem; font-weight:700;">{pct}% Rate</span>'
                )

    html = (
        '<div style="background:#FFFFFF; border:1px solid #E2E8F0; border-left:4px solid #4F46E5; '
        'padding:20px 22px; border-radius:16px; box-shadow:0 4px 14px -4px rgba(15,23,42,0.06); margin-bottom:12px;">'
        '<div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px;">'
        f'<h3 style="margin:0; color:#0F172A; font-size:1.18rem; font-weight:700; line-height:1.3;">{name}</h3>'
        f'{rate_badge}'
        '</div>'
        '<div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin:10px 0 14px 0;">'
        f'<span style="background:#EEF2FF; color:#4F46E5; padding:3px 10px; border-radius:8px; font-size:0.8rem; font-weight:600;">{code}</span>'
        f'<span style="background:#F1F5F9; color:#475569; padding:3px 10px; border-radius:8px; font-size:0.8rem; font-weight:500;">Section {section}</span>'
        '</div>'
    )
    if stats:
        html += '<div style="display:flex; gap:8px; flex-wrap:wrap;">'
        for icon, label, value in stats:
            html += (
                '<div style="background:#F8FAFC; border:1px solid #E2E8F0; padding:6px 12px; '
                f'border-radius:10px; font-size:0.85rem; color:#334155;">{icon} <b style="color:#0F172A;">{value}</b> {label}</div>'
            )
        html += '</div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)
    if footer_callback:
        footer_callback()
