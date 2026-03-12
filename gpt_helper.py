import openai
import os
from dotenv import load_dotenv
from models import SessionLocal, Complaint

# ✅ .env 파일 로드 및 API 키 설정
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def get_feedback_examples(n=5):
    """최근 피드백된 민원 중 예시용으로 n개 반환"""
    session = SessionLocal()
    feedbacks = session.query(Complaint).filter(
        Complaint.feedback_flag == True,
        Complaint.actual_department.isnot(None)
    ).order_by(Complaint.id.desc()).limit(n).all()
    session.close()

    examples = ""
    for f in feedbacks:
        examples += f'민원: "{f.content}" → {f.actual_department}\n'
    return examples.strip()

def classify_department(complaint_text: str) -> str:
    feedback_examples = get_feedback_examples()

    prompt = f"""
다음은 민원 내용을 읽고 담당 부서를 분류하는 예시입니다.
가능한 부서: 도로과, 치안과, 환경과, 기타

[예시]
{feedback_examples}

[분류할 민원]
민원: "{complaint_text}"
적절한 부서:
"""

    response = openai.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()
