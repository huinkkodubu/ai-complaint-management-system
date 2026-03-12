# login.py
import streamlit as st

ADMIN_USERS = {
    "road_admin": {"password": "1234", "department": "도로과"},
    "police_admin": {"password": "1234", "department": "치안과"},
    "env_admin": {"password": "1234", "department": "환경과"},
    "etc_admin": {"password": "1234", "department": "기타"},
}

st.set_page_config(page_title="🔐 관리자 로그인")

st.title("🔐 공무원 로그인")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("login"):
        username = st.text_input("아이디")
        password = st.text_input("비밀번호", type="password")
        submitted = st.form_submit_button("로그인")
        
        if submitted:
            user = ADMIN_USERS.get(username)
            if user and user["password"] == password:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.department = user["department"]
                st.success(f"✅ {username}님 로그인 성공!")
                st.switch_page("manage_secure") 
            else:
                st.error("❌ 로그인 실패: ID 또는 비밀번호가 틀렸습니다.")
