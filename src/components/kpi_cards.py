import streamlit as st


def render_kpi_cards(metrics):
    """Render a responsive row of SaaS KPI summary cards.

    metrics: list of tuples (label, value, subtext, accent_color)
    """
    if not metrics:
        return
    cards_html = '<div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(180px, 1fr)); gap:14px; margin:0.5rem 0 1.25rem 0;">'
    for label, value, subtext, accent in metrics:
        cards_html += (
            f'<div style="background:#FFFFFF; border:1px solid #E2E8F0; border-top:3px solid {accent}; '
            'border-radius:16px; padding:16px 18px; box-shadow:0 4px 12px -4px rgba(15,23,42,0.05);">'
            f'<div style="font-size:0.75rem; font-weight:600; text-transform:uppercase; letter-spacing:0.04em; color:#64748B;">{label}</div>'
            f'<div style="font-family:\'Plus Jakarta Sans\',sans-serif; font-size:1.7rem; font-weight:800; color:#0F172A; margin:6px 0 2px 0; line-height:1.15;">{value}</div>'
            f'<div style="font-size:0.8rem; color:#64748B;">{subtext}</div>'
            '</div>'
        )
    cards_html += '</div>'
    st.markdown(cards_html, unsafe_allow_html=True)
