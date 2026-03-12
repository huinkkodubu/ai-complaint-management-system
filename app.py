# app.py - 민원 접수 + GPT 부서 분류 + 유사 민원 확인
import streamlit as st
import os
from models import SessionLocal, Complaint
from gpt_helper import classify_department
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Sentence-BERT 모델 로드 (1회)
model = SentenceTransformer("jhgan/ko-sbert-sts") 

# 유사 민원 판단
def is_same_location(loc1: str, loc2: str) -> bool:
    return loc1.strip() == loc2.strip()

def get_similar_complaints_with_location(new_text, new_location, threshold=0.7):
    session = SessionLocal()
    complaints = session.query(Complaint).all()
    session.close()

    existing_texts = [c.content for c in complaints]
    existing_locations = [c.location for c in complaints]

    if not existing_texts:
        return []

    all_texts = [new_text] + existing_texts
    embeddings = model.encode(all_texts)

    new_embedding = embeddings[0].reshape(1, -1)
    existing_embeddings = embeddings[1:]
    similarities = cosine_similarity(new_embedding, existing_embeddings)[0]

    similar_complaints = []
    for i, score in enumerate(similarities):
        if score >= threshold and is_same_location(new_location, existing_locations[i]):
            similar_complaints.append({
                "text": existing_texts[i],
                "location": existing_locations[i],
                "score": round(float(score), 3)
            })

    return similar_complaints

# 파일 저장 경로 설정
SAVE_DIR = "uploads"
os.makedirs(SAVE_DIR, exist_ok=True)

# Streamlit 설정
st.set_page_config(page_title="📮 민원 접수 시스템", page_icon="📬")
st.title("📮 민원 접수 시스템")
st.markdown("AI가 민원을 분석하고, 유사 민원까지 안내합니다.")

# 입력 폼
with st.form("complaint_form"):
    name = st.text_input("👤 이름")
    email = st.text_input("📧 이메일 (선택사항)")
    phone = st.text_input("📱 전화번호 (선택사항)")
    location = st.text_input("📍 위치 (예: 서울시 강남구 역삼동)")
    content = st.text_area("📝 민원 내용")
    uploaded_file = st.file_uploader("📎 사진 또는 영상 첨부", type=["jpg", "png", "mp4"])
    submitted = st.form_submit_button("✅ 민원 접수하기")

# 접수 처리
if submitted:
    if not all([name, location, content]):
        st.warning("⚠️ 이름, 위치, 민원 내용을 모두 입력해주세요.")
    else:
        # 유사 민원 안내
        similar_results = get_similar_complaints_with_location(content, location)
        if similar_results:
            st.warning("⚠️ 해당 위치에서 유사한 민원이 이미 접수되어 있습니다.")
            for item in similar_results:
                st.markdown(f"- **내용:** {item['text']} (유사도: {item['score']})")
                st.markdown("---")

        # 파일 저장
        file_name = None
        if uploaded_file:
            file_name = uploaded_file.name
            file_path = os.path.join(SAVE_DIR, file_name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

        # GPT 부서 분류
        auto_department = classify_department(content)

        # DB 저장
        session = SessionLocal()
        new_complaint = Complaint(
            name=name,
            email=email,
            phone=phone,
            complaint_type=auto_department,
            location=location,
            content=content,
            file_name=file_name
        )
        session.add(new_complaint)
        session.commit()
        session.close()

        # 완료 메시지
        st.success(f"✅ 민원이 '{auto_department}'로 분류되어 접수되었습니다.")
        st.markdown("### 📄 접수 내용 요약")
        st.write(f"- 이름: {name}")
        st.write(f"- 이메일: {email or '미입력'}")
        st.write(f"- 전화번호: {phone or '미입력'}")
        st.write(f"- 위치: {location}")
        st.write(f"- 내용: {content}")
        st.write(f"- 분류된 부서: {auto_department}")
        if uploaded_file:
            st.write(f"- 첨부파일: {file_name}")
