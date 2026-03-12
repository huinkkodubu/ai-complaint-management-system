# check_complaint.py
import streamlit as st
from models import SessionLocal, Complaint

st.set_page_config(page_title="📋 내 민원 조회", page_icon="🔍")
st.title("🔍 내 민원 조회")

st.markdown("본인이 접수한 민원을 확인하려면 이메일 또는 전화번호를 입력하세요.")

# 선택 옵션
query_type = st.radio("🔑 조회 방식", ["이메일", "전화번호"])
query_value = st.text_input("입력")

# 조회 버튼
if st.button("🔍 민원 조회하기"):
    if not query_value:
        st.warning("값을 입력하세요.")
    else:
        session = SessionLocal()
        try:
            if query_type == "이메일":
                results = session.query(Complaint).filter(Complaint.email == query_value).order_by(Complaint.id.desc()).all()
            else:
                results = session.query(Complaint).filter(Complaint.phone == query_value).order_by(Complaint.id.desc()).all()
        finally:
            session.close()

        if results:
            st.success(f"총 {len(results)}건의 민원이 조회되었습니다.")
            for c in results:
                with st.expander(f"📍 민원 ID {c.id} | 위치: {c.location}"):
                    st.write(f"**이름:** {c.name}")
                    st.write(f"**내용:** {c.content}")
                    st.write(f"**상태:** {c.status}")
                    st.write(f"**분류된 부서:** {c.complaint_type}")
                    st.write(f"**회신:** {c.reply if c.reply else '회신 대기 중'}")
        else:
            st.warning("일치하는 민원이 없습니다.")
