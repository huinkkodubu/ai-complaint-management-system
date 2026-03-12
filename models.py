from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# PostgreSQL 연결 문자열
DB_URL = "postgresql://postgres:admin123@localhost:5432/smart_complaints"

# 기본 구성
Base = declarative_base()

# 민원 테이블 정의
class Complaint(Base):
    __tablename__ = 'complaints'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    complaint_type = Column(String(50))
    location = Column(String(200))
    content = Column(Text)
    file_name = Column(String(200), nullable=True)

    # 👇 추가 필드
    status = Column(String(20), default="접수됨")
    reply = Column(Text, nullable=True)
    feedback_flag = Column(Boolean, default=False)
    actual_department = Column(String(50), nullable=True)
    email = Column(String(100), nullable=True)   # 민원인 이메일
    phone = Column(String(20), nullable=True)    # 민원인 전화번호

# ✅ 여기서부터 DB 연결을 위한 설정
engine = create_engine(DB_URL, echo=True)
SessionLocal = sessionmaker(bind=engine)
  
# 테이블 생성 함수
def init_db():
    Base.metadata.create_all(bind=engine)