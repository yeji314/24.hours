"""
데이터베이스 모델 정의
SQLAlchemy ORM을 사용한 테이블 스키마 정의
"""
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Product(Base):
    """상품 정보 테이블"""
    
    __tablename__ = "products"
    
    # 기본 키
    id = Column(Integer, primary_key=True, autoincrement=True)
    
    # 상품 정보
    product_name = Column(String, nullable=False, index=True)
    price = Column(String, nullable=True)  # "1,200원" 형태로 저장
    category = Column(String, nullable=True)
    image_url = Column(String, nullable=True)
    product_url = Column(String, nullable=False, unique=True)  # 중복 방지
    
    # 메타 정보
    collected_date = Column(DateTime, default=datetime.now, nullable=False)
    posted_at = Column(DateTime, nullable=True)  # 게시 완료 시간
    is_posted = Column(Boolean, default=False, nullable=False, index=True)
    
    # 게시 관련
    post_content = Column(String, nullable=True)  # 게시된 콘텐츠
    threads_post_id = Column(String, nullable=True)  # Threads 게시물 ID
    
    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.product_name}', posted={self.is_posted})>"

