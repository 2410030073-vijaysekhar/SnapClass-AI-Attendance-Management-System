import streamlit as st
from src.components.header import header_home
from src.ui.base_layout import style_base_layout, style_background_home


STUDENT_SVG = (
    '<div style="width:72px; height:72px; border-radius:18px; background:#EEF2FF; display:flex; align-items:center; justify-content:center; margin-bottom:1rem;">'
    '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<path d="M12 3L2 8L12 13L22 8L12 3Z" stroke="#4F46E5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M6 10.5V16C6 17.6569 8.68629 19 12 19C15.3137 19 18 17.6569 18 16V10.5" stroke="#4F46E5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M22 8V14" stroke="#0EA5E9" stroke-width="2" stroke-linecap="round"/>'
    '</svg>'
    '</div>'
)

TEACHER_SVG = (
    '<div style="width:72px; height:72px; border-radius:18px; background:#E0F2FE; display:flex; align-items:center; justify-content:center; margin-bottom:1rem;">'
    '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<rect x="3" y="4" width="18" height="12" rx="2.5" stroke="#0284C7" stroke-width="2"/>'
    '<path d="M8 20H16M12 16V20" stroke="#0284C7" stroke-width="2" stroke-linecap="round"/>'
    '<path d="M8.5 10.5L11 13L15.5 8.5" stroke="#4F46E5" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
    '</div>'
)


def home_screen():
    header_home()
    style_background_home()
    style_base_layout()
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown(STUDENT_SVG, unsafe_allow_html=True)
        st.subheader("I'm a Student")
        st.caption("Sign in with FaceID, enroll in classes, and track your attendance.")
        if st.button('Student Portal', type='primary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
            st.session_state['login_type'] = 'student'
            st.rerun()
    with col2:
        st.markdown(TEACHER_SVG, unsafe_allow_html=True)
        st.subheader("I'm a Teacher")
        st.caption("Manage subjects, run AI face or voice scans, and view class records.")
        if st.button('Teacher Portal', type='primary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
            st.session_state['login_type'] = 'teacher'
            st.rerun()
