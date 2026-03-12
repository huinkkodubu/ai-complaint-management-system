# AI Complaint Management System

AI 기반 민원 접수 및 관리 시스템입니다.  
사용자가 민원을 접수하면 AI가 민원 내용을 분석하여 담당 부서를 자동으로 분류하고,  
기존 민원과의 유사도를 분석하여 중복 민원을 안내합니다.

또한 관리자 페이지를 통해 민원 처리 상태를 관리하고 통계 데이터를 확인할 수 있습니다.

---

# 주요 기능

## 1. 민원 접수 시스템
- 사용자 이름, 위치, 민원 내용 입력
- 사진 또는 영상 첨부 가능
- Streamlit 기반 웹 인터페이스

## 2. AI 기반 민원 분류
- OpenAI API를 활용하여 민원 내용을 분석
- 민원 내용을 기반으로 담당 부서를 자동 분류

## 3. 유사 민원 탐지
- Sentence-BERT 기반 문장 임베딩
- Cosine Similarity를 이용한 유사 민원 분석
- 같은 위치에서 이미 접수된 유사 민원 안내

## 4. 데이터베이스 저장
- SQLAlchemy ORM 사용
- PostgreSQL 데이터베이스 연동
- 민원 데이터 영구 저장

## 5. 관리자 시스템
- 관리자 로그인 기능
- 민원 목록 확인
- 민원 처리 상태 관리
- 민원 통계 시각화 (Altair)

---

# System Architecture

```text
User Complaint Input
        ↓
AI Department Classification (OpenAI)
        ↓
Similar Complaint Detection (Sentence-BERT)
        ↓
Database Storage (PostgreSQL)
        ↓
Admin Review & Management
Project Structure
ai-complaint-management-system

admin_app/           관리자 기능
pages/               관리자 페이지 (Streamlit multi-page)
uploads/             첨부파일 저장 폴더

app.py               민원 접수 메인 시스템
login.py             관리자 로그인
models.py            데이터베이스 모델
create_tables.py     DB 테이블 생성
check_complaint.py   민원 검증
cluster_helper.py    유사 민원 분석
gpt_helper.py        AI 민원 분류
admin_feedback.py    관리자 피드백

requirements.txt     필요한 라이브러리 목록
README.md            프로젝트 설명
Tech Stack
Backend

Python

Web Framework

Streamlit

AI / NLP

OpenAI API

Sentence Transformers

Machine Learning

Scikit-learn

Database

PostgreSQL

SQLAlchemy

Data Visualization

Pandas

Altair

Installation
1. Clone the repository
git clone https://github.com/your-github-id/ai-complaint-management-system.git

또는 GitHub에서 ZIP 다운로드

2. Install dependencies
pip install -r requirements.txt
3. Environment setup

프로젝트 루트에 .env 파일 생성

OPENAI_API_KEY=your_openai_api_key
4. Create database tables
python create_tables.py
5. Run the application
streamlit run app.py

웹 브라우저에서 시스템이 실행됩니다.

Admin Page

관리자는 로그인 후 다음 기능을 사용할 수 있습니다.

민원 목록 조회

민원 처리 상태 변경

민원 통계 확인

민원 데이터 관리

Project Purpose

공공 민원 시스템에서는 동일한 민원이 반복적으로 접수되는 문제가 있습니다.

이 프로젝트는 다음 문제를 해결하기 위해 개발되었습니다.

AI 기반 자동 민원 분류

유사 민원 탐지를 통한 중복 민원 감소

관리자 중심 민원 처리 시스템 구축

데이터 기반 민원 관리

Future Improvements

이미지 기반 민원 분석 기능

지도 기반 민원 위치 시각화

민원 자동 처리 시스템

관리자 대시보드 개선

License

This project is for educational purposes.