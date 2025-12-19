"""
데이터베이스 연결 및 세션 관리
SQLite 데이터베이스 초기화 및 CRUD 작업 제공
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.exc import IntegrityError
from typing import Optional, List
from datetime import datetime
import logging

from app.db.models import Base, Product
from app.config import get_settings

logger = logging.getLogger(__name__)

# 설정 로드
settings = get_settings()

# 데이터베이스 엔진 생성
engine = create_engine(
    f"sqlite:///{settings.database_path}",
    echo=False,  # SQL 로그 출력 비활성화
    connect_args={"check_same_thread": False}  # SQLite 멀티스레드 지원
)

# 세션 팩토리
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db():
    """데이터베이스 초기화 (테이블 생성)"""
    Base.metadata.create_all(bind=engine)
    logger.info("데이터베이스 초기화 완료")


def get_db() -> Session:
    """데이터베이스 세션 생성 (컨텍스트 매니저용)"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class ProductRepository:
    """상품 데이터 CRUD 작업"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_product(
        self,
        product_name: str,
        product_url: str,
        price: Optional[str] = None,
        category: Optional[str] = None,
        image_url: Optional[str] = None
    ) -> Optional[Product]:
        """
        새로운 상품 추가
        중복 URL은 무시됨
        """
        try:
            product = Product(
                product_name=product_name,
                product_url=product_url,
                price=price,
                category=category,
                image_url=image_url,
                collected_date=datetime.now()
            )
            self.db.add(product)
            self.db.commit()
            self.db.refresh(product)
            logger.info(f"상품 추가 성공: {product_name}")
            return product
        except IntegrityError:
            self.db.rollback()
            logger.warning(f"중복 상품 무시: {product_url}")
            return None
        except Exception as e:
            self.db.rollback()
            logger.error(f"상품 추가 실패: {e}")
            return None
    
    def get_unposted_products(self) -> List[Product]:
        """게시되지 않은 상품 목록 조회"""
        return self.db.query(Product).filter(Product.is_posted == False).all()
    
    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """ID로 상품 조회"""
        return self.db.query(Product).filter(Product.id == product_id).first()
    
    def mark_as_posted(
        self,
        product_id: int,
        post_content: str,
        threads_post_id: Optional[str] = None
    ) -> bool:
        """
        상품을 게시 완료 상태로 변경
        """
        try:
            product = self.get_product_by_id(product_id)
            if not product:
                logger.error(f"상품을 찾을 수 없음: ID {product_id}")
                return False
            
            product.is_posted = True
            product.posted_at = datetime.now()
            product.post_content = post_content
            product.threads_post_id = threads_post_id
            
            self.db.commit()
            logger.info(f"상품 게시 완료: {product.product_name}")
            return True
        except Exception as e:
            self.db.rollback()
            logger.error(f"게시 상태 업데이트 실패: {e}")
            return False
    
    def get_all_products(self, limit: int = 100) -> List[Product]:
        """모든 상품 조회 (최근순)"""
        return self.db.query(Product).order_by(Product.collected_date.desc()).limit(limit).all()
    
    def count_unposted(self) -> int:
        """게시되지 않은 상품 수"""
        return self.db.query(Product).filter(Product.is_posted == False).count()

