import streamlit as st
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.header import header_dashboard
from PIL import Image
import numpy as np
from src.pipelines.face_pipeline import predict_attendance, get_face_embeddings, train_classifier
from src.pipelines.voice_pipeline import get_voice_embedding
from src.database.db import get_all_students, create_student, get_student_subjects, get_student_attendance, unenroll_student_to_subject
import time
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card
from src.components.kpi_cards import render_kpi_cards


def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']
    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"""Welcome, {student_data['name']} """)
        if st.button("Logout", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data
            st.rerun()
    st.space()
    c1, c2 = st.columns(2)
    with c1:
        st.header('Your Enrolled Subjects')
    with c2:
        if st.button('Enroll in Subject', type='primary', width='stretch'):
            enroll_dialog()
    st.divider()
    with st.spinner('Loading your enrolled subjects..'):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)
        stats_map = {}
        for log in logs:
            sid = log['subject_id']
            if sid not in stats_map:
                stats_map[sid] = {"total": 0, "attended": 0}
            stats_map[sid]['total'] += 1
            if log.get('is_present'):
                stats_map[sid]['attended'] += 1
        total_classes = len(logs)
        attended_classes = sum(1 for log in logs if log.get('is_present'))
        overall_pct = f"{round((attended_classes / total_classes) * 100)}%" if total_classes > 0 else "—"
        render_kpi_cards([
            ("Enrolled Subjects", len(subjects), "Active courses", "#4F46E5"),
            ("Classes Attended", f"{attended_classes}/{total_classes}", "Recorded sessions", "#0EA5E9"),
            ("Attendance Rate", overall_pct, "Overall percentage", "#10B981"),
        ])
        cols = st.columns(2)
        for i, sub_node in enumerate(subjects):
            sub = sub_node['subjects']
            sid = sub['subject_id']
            stats = stats_map.get(sid, {"total": 0, "attended": 0})

            def unenroll_button(subject_id=sid, subject_name=sub['name']):
                if st.button(
                    "Unenroll from this course",
                    key=f"unenroll_{subject_id}",
                    type='tertiary',
                    width='stretch',
                    icon=':material/delete_forever:'
                ):
                    unenroll_student_to_subject(student_id, subject_id)
                    st.toast(f"Unenrolled from {subject_name} successfully!")
                    st.rerun()

            with cols[i % 2]:
                subject_card(
                    name=sub['name'],
                    code=sub['subject_code'],
                    section=sub['section'],
                    stats=[
                        ('📅', 'Total', stats['total']),
                        ('✅', 'Attended', stats['attended']),
                    ],
                    footer_callback=unenroll_button
                )


def _complete_student_login(student):
    st.session_state.is_logged_in = True
    st.session_state.user_role = 'student'
    st.session_state.student_data = student


def _render_student_login():
    st.header('Login using FaceID', text_alignment='center')
    st.caption("Look straight at the camera with good lighting to verify your identity.")
    photo_source = st.camera_input("Position your face in the center", key="student_login_cam")
    if photo_source:
        img = np.array(Image.open(photo_source).convert('RGB'))
        with st.spinner('AI is verifying your face...'):
            detected, _, num_faces = predict_attendance(img, threshold=0.45)
        if num_faces == 0:
            st.warning('Face not found! Please make sure your face is visible and well-lit.')
        elif num_faces > 1:
            st.warning('Multiple faces detected! Only one person should be in front of the camera.')
        elif detected:
            student_id = list(detected.keys())[0]
            all_students = get_all_students()
            student = next((s for s in all_students if int(s['student_id']) == int(student_id)), None)
            if student:
                _complete_student_login(student)
                st.toast(f"Welcome back, {student['name']}!")
                time.sleep(1)
                st.rerun()
            else:
                st.error('Student record not found in database. Please register again.')
        else:
            st.warning("Face not recognized! Access denied — if you're a new student, please register below.")
            if st.button("Switch to Register New Student", type="primary", width='stretch'):
                st.session_state.student_auth_mode = 'register'
                st.rerun()


def _render_student_register():
    st.header('Register New Student', text_alignment='center')
    with st.container(border=True):
        new_name = st.text_input("Full Name", placeholder='E.g. Vijay Sekhar')
        reg_photo = st.camera_input("Capture your face photo for FaceID", key="student_reg_cam")
        st.subheader('Optional: Voice Enrollment')
        st.info("Record a short voice clip to enable voice attendance.")
        audio_data = None
        try:
            audio_data = st.audio_input('Record a phrase like "I am present, my name is ..."', key="student_reg_audio")
        except Exception:
            st.warning('Voice recording unavailable right now. You can still register with FaceID.')

        if st.button('Create Account', type='primary', width='stretch'):
            if not new_name or not new_name.strip():
                st.warning('Please enter your name!')
                return
            if not reg_photo:
                st.warning('Please capture a photo of your face first!')
                return
            with st.spinner('Creating your student profile...'):
                img = np.array(Image.open(reg_photo).convert('RGB'))
                encodings = get_face_embeddings(img)
                if not encodings:
                    st.error('Could not detect a clear face in the photo. Please retake in good lighting.')
                    return
                if len(encodings) > 1:
                    st.warning('Multiple faces detected. Please capture a photo with only your face.')
                    return
                face_emb = encodings[0].tolist()
                voice_emb = None
                if audio_data:
                    try:
                        voice_emb = get_voice_embedding(audio_data.read())
                    except Exception:
                        voice_emb = None
                try:
                    response_data = create_student(new_name.strip(), face_embedding=face_emb, voice_embedding=voice_emb)
                except Exception as e:
                    st.error(f'Failed to save student profile: {e}')
                    return
                if response_data:
                    train_classifier()
                    _complete_student_login(response_data[0])
                    st.toast(f'Profile created! Welcome, {new_name.strip()}!')
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error('Could not create profile in database. Please try again.')


def student_screen():
    style_background_dashboard()
    style_base_layout()
    if "student_data" in st.session_state:
        student_dashboard()
        return

    c1, c2 = st.columns(2, vertical_alignment='center', gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home", type='secondary', key='loginbackbtn', shortcut="control+backspace"):
            st.session_state['login_type'] = None
            st.rerun()

    st.space()
    if 'student_auth_mode' not in st.session_state:
        st.session_state.student_auth_mode = 'login'

    tab_login, tab_register = st.columns(2)
    with tab_login:
        login_btn_type = "primary" if st.session_state.student_auth_mode == 'login' else "tertiary"
        if st.button('FaceID Login', type=login_btn_type, width='stretch', icon=':material/face:'):
            st.session_state.student_auth_mode = 'login'
            st.rerun()
    with tab_register:
        reg_btn_type = "primary" if st.session_state.student_auth_mode == 'register' else "tertiary"
        if st.button('Register New Student', type=reg_btn_type, width='stretch', icon=':material/person_add:'):
            st.session_state.student_auth_mode = 'register'
            st.rerun()

    st.divider()
    if st.session_state.student_auth_mode == 'login':
        _render_student_login()
    else:
        _render_student_register()
