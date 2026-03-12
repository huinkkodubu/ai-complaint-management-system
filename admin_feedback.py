# pages/admin_feedback.py
import streamlit as st
from models import SessionLocal, Complaint

st.set_page_config(page_title="📊 AI 분류 오류 피드백", page_icon="⚠️")
st.title("📊 AI 분류 오류 피드백 목록")

# 로그인 확인
if not st.session_state.get("logged_in"):
    st.error("🚫 먼저 로그인해주세요.")
    st.stop()

department = st.session_state.department

# 피드백된 민원 가져오기
session = SessionLocal()
feedbacks = session.query(Complaint).filter(
    Complaint.feedback_flag == True,
    Complaint.actual_department == department
).order_by(Complaint.id.desc()).all()
session.close()

if not feedbacks:
    st.info("✅ 현재 부서에서 정정된 피드백 민원이 없습니다.")
else:
    st.markdown(f"총 {len(feedbacks)}건의 피드백이 있습니다.\n")
    for fb in feedbacks:
        with st.expander(f"📍 ID {fb.id} | 위치: {fb.location}"):
            st.write(f"**📝 민원 내용:** {fb.content}")
            st.write(f"**🤖 GPT 판단:** {fb.complaint_type}")
            st.write(f"**✅ 정정 부서:** {fb.actual_department}")
            st.write(f"**📬 회신:** {fb.reply or '작성되지 않음'}")