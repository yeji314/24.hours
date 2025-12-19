"""
데이터베이스 테스트 스크립트
데이터베이스 연결 및 CRUD 작업을 테스트합니다.
"""
import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.db.database import init_db, SessionLocal, ProductRepository
import logging

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def test_database():
    """데이터베이스 테스트"""
    logger.info("=== 데이터베이스 테스트 시작 ===")
    
    # 데이터베이스 초기화
    init_db()
    logger.info("✅ 데이터베이스 초기화 완료")
    
    db = SessionLocal()
    try:
        repo = ProductRepository(db)
        
        # 테스트 상품 추가
        logger.info("\n--- 테스트 상품 추가 ---")
        test_product = repo.create_product(
            product_name="테스트 상품",
            product_url="https://test.com/product/test",
            price="1,000원",
            category="테스트",
            image_url="https://test.com/image.jpg"
        )
        
        if test_product:
            logger.info(f"✅ 상품 추가 성공: ID {test_product.id}")
        
        # 중복 테스트
        logger.info("\n--- 중복 상품 추가 테스트 ---")
        duplicate = repo.create_product(
            product_name="테스트 상품",
            product_url="https://test.com/product/test",
            price="1,000원"
        )
        
        if not duplicate:
            logger.info("✅ 중복 방지 정상 작동")
        
        # 상품 조회
        logger.info("\n--- 상품 조회 ---")
        all_products = repo.get_all_products(limit=10)
        logger.info(f"✅ 총 {len(all_products)}개 상품 조회")
        
        for product in all_products[:5]:
            logger.info(f"  - {product.product_name} (게시: {product.is_posted})")
        
        # 미게시 상품 수
        logger.info("\n--- 미게시 상품 통계 ---")
        unposted_count = repo.count_unposted()
        logger.info(f"✅ 미게시 상품: {unposted_count}개")
        
        logger.info("\n=== 데이터베이스 테스트 완료 ===")
        
    finally:
        db.close()


if __name__ == "__main__":
    test_database()

