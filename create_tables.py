# create_tables.py
# -*- coding: utf-8 -*-

from models import Base, engine

# 기존 테이블 삭제
Base.metadata.drop_all(bind=engine)

# 새 테이블 생성 (email, phone 포함)
Base.metadata.create_all(bind=engine)

print("✅ complaints 테이블 재생성 완료!")