# manage_secure.py
import streamlit as st
from models import SessionLocal, Complaint
import smtplib
from email.mime.text import MIMEText
import pandas as pd
import altair as alt
from collections import Counter
from datetime import datetime

st.set_page_config(page_title="민원처리", page_icon="🛠️")
st.title("🛠️ 이관된 민원 처리")

# 이메일 전송 함수
def send_email(to_email, subject, body):
    from_email = "your_email@gmail.com"
    app_password = "your_app_password"
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = from_email
    msg['To'] = to_email

    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(from_email, app_password)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        print("이메일 전송 실패:", e)

# 로그인 체크
if not st.session_state.get("logged_in"):
    st.error("🚫 먼저 login.py에서 로그인하세요.")
    st.stop()

department = st.session_state.department
st.markdown(f"👤 로그인 부서: **{department}**")

# 민원 불러오기
session = SessionLocal()
complaints = session.query(Complaint).filter(
    Complaint.complaint_type == department
).order_by(Complaint.id.desc()).all()
session.close()

# 통계 시각화 (상단)
if complaints:
    status_counts = Counter([c.status for c in complaints if c.status])
    status_df = pd.DataFrame.from_dict(status_counts, orient='index', columns=["건수"]).reset_index()
    status_df.columns = ["상태", "건수"]

    date_list = [datetime.now().date() for _ in complaints]
    date_counts = Counter(date_list)
    date_df = pd.DataFrame(sorted(date_counts.items()), columns=["날짜", "건수"])

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📊 처리 상태별 민원 수")
        bar_chart = alt.Chart(status_df).mark_bar(size=30).encode(
            x='상태:N', y='건수:Q', color='상태:N'
        ).properties(width=300, height=250)
        st.altair_chart(bar_chart, use_container_width=True)

    with col2:
        st.markdown("### 📈 날짜별 민원 접수 추이")
        line_chart = alt.Chart(date_df).mark_line(point=True).encode(
            x='날짜:T', y='건수:Q', tooltip=['날짜:T', '건수:Q']
        ).properties(width=300, height=250)
        st.altair_chart(line_chart, use_container_width=True)

# 민원 상태별 분리 탭 추가
탭1, 탭2, 탭3 = st.tabs(["📥 접수됨/처리중", "📁 완료된 민원", "🛠️ 피드백된 민원"])

with 탭1:
    st.subheader("📥 처리할 민원")
    for c in complaints:
        if c.status in ["접수됨", "처리중"] and not c.feedback_flag:
            with st.expander(f"📍 ID {c.id} | {c.location}"):
                st.write(f"**내용:** {c.content}")
                st.write(f"**상태:** {c.status}")

                new_status = st.selectbox(
                    "상태 변경",
                    ["접수됨", "처리중", "완료"],
                    index=["접수됨", "처리중", "완료"].index(c.status),
                    key=f"status_{c.id}"
                )

                reply_content = ""
                if new_status == "완료":
                    reply_content = st.text_area("📨 회신 내용 작성", key=f"reply_{c.id}")

                feedback_given = st.checkbox("❌ AI 분류가 잘못되었습니다", key=f"fb_flag_{c.id}")
                actual_department = None
                if feedback_given:
                    actual_department = st.selectbox(
                        "올바른 부서를 선택하세요",
                        ["도로과", "치안과", "환경과", "기타"],
                        key=f"fb_dept_{c.id}"
                    )

                if st.button("💾 상태 저장", key=f"save_{c.id}"):
                    update_session = SessionLocal()
                    complaint = update_session.query(Complaint).filter(Complaint.id == c.id).first()
                    complaint.status = new_status
                    if new_status == "완료" and reply_content:
                        complaint.reply = reply_content
                        if complaint.email:
                            send_email(
                                to_email=complaint.email,
                                subject="[민원 회신] 귀하의 민원이 처리되었습니다",
                                body=f"{complaint.name}님, 민원이 처리되었습니다.\n\n내용: {complaint.content}\n\n회신: {reply_content}"
                            )
                    if feedback_given and actual_department:
                        complaint.feedback_flag = True
                        complaint.actual_department = actual_department
                        complaint.complaint_type = actual_department  # 실제 부서로 이동 처리
                    update_session.commit()
                    update_session.close()
                    st.success(f"✅ 민원 ID {c.id} 상태가 '{new_status}'로 변경되었습니다.")
