"""
GitHub Actions에서 실행되는 일일 작업 스크립트
1. CU 신상품 크롤링
2. 데이터베이스 저장
3. 오늘의 상품 선택
4. Threads 게시
"""
import asyncio
import sys
import logging
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.config import get_settings
from app.db.database import init_db, SessionLocal, ProductRepository
from app.crawler.cu import CUCrawler
from app.services.selector import ProductSelector
from app.services.content import ContentGenerator
from app.services.threads import ThreadsAPI
from app.services.threads_mock import MockThreadsAPI

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


async def crawl_and_save():
    """1단계: 크롤링 및 저장"""
    logger.info("=" * 50)
    logger.info("1단계: CU 신상품 크롤링 시작")
    logger.info("=" * 50)
    
    settings = get_settings()
    crawler = CUCrawler(settings.cu_url)
    
    # 크롤링 실행
    products = await crawler.crawl()
    
    if not products:
        logger.warning("크롤링된 상품이 없습니다")
        return 0
    
    # 데이터베이스에 저장
    db = SessionLocal()
    try:
        repo = ProductRepository(db)
        saved_count = 0
        
        for product_data in products:
            result = repo.create_product(
                product_name=product_data["product_name"],
                product_url=product_data["product_url"],
                price=product_data.get("price"),
                category=product_data.get("category"),
                image_url=product_data.get("image_url")
            )
            if result:
                saved_count += 1
        
        logger.info(f"✅ 총 {len(products)}개 상품 중 {saved_count}개 신규 저장")
        return saved_count
        
    except Exception as e:
        logger.error(f"❌ 데이터 저장 실패: {e}")
        return 0
    finally:
        db.close()


def select_product():
    """2단계: 오늘의 상품 선택"""
    logger.info("=" * 50)
    logger.info("2단계: 오늘의 상품 선택")
    logger.info("=" * 50)
    
    db = SessionLocal()
    try:
        selector = ProductSelector(db)
        
        # 미게시 상품 수 확인
        unposted_count = selector.get_unposted_count()
        
        if unposted_count == 0:
            logger.warning("⚠️  게시 가능한 상품이 없습니다")
            return None
        
        # 상품 선택 (무작위)
        product = selector.select_daily_product(strategy="random")
        
        if product:
            logger.info(f"✅ 선택된 상품: {product.product_name}")
            logger.info(f"   가격: {product.price or '미정'}")
            logger.info(f"   카테고리: {product.category or '없음'}")
            return product
        else:
            logger.warning("⚠️  상품 선택 실패")
            return None
            
    except Exception as e:
        logger.error(f"❌ 상품 선택 실패: {e}")
        return None
    finally:
        db.close()


async def post_to_threads(product):
    """3단계: Threads 게시"""
    logger.info("=" * 50)
    logger.info("3단계: Threads 게시")
    logger.info("=" * 50)
    
    settings = get_settings()
    
    # Mock 모드 체크
    use_mock = settings.mock_mode or settings.environment == "development"
    
    if use_mock:
        logger.warning("🧪 Mock 모드 활성화됨 - 실제 게시는 이루어지지 않습니다")
    
    # API 토큰 검증 (Mock 모드가 아닐 때만)
    if not use_mock and (not settings.threads_access_token or not settings.threads_user_id):
        logger.error("❌ Threads API 토큰이 설정되지 않았습니다")
        logger.info("💡 .env 파일 또는 GitHub Secrets에 THREADS_ACCESS_TOKEN과 THREADS_USER_ID를 설정하세요")
        logger.info("💡 또는 .env에 MOCK_MODE=true를 설정하여 테스트 모드로 실행하세요")
        return False
    
    try:
        # 콘텐츠 생성
        content_gen = ContentGenerator()
        post_text = content_gen.generate_post_text(
            product_name=product.product_name,
            price=product.price,
            category=product.category
        )
        
        logger.info(f"생성된 게시글:\n{post_text}\n")
        
        # Threads API 클라이언트 (Mock 또는 실제)
        if use_mock:
            threads_api = MockThreadsAPI(
                access_token="mock_token",
                user_id="mock_user"
            )
        else:
            threads_api = ThreadsAPI(
                access_token=settings.threads_access_token,
                user_id=settings.threads_user_id
            )
        
        # 게시 실행
        post_id = await threads_api.post(
            text=post_text,
            image_url=product.image_url
        )
        
        if post_id:
            logger.info(f"✅ Threads 게시 성공: {post_id}")
            
            # 데이터베이스 업데이트
            db = SessionLocal()
            try:
                repo = ProductRepository(db)
                repo.mark_as_posted(
                    product_id=product.id,
                    post_content=post_text,
                    threads_post_id=post_id
                )
                logger.info("✅ 데이터베이스 업데이트 완료")
            finally:
                db.close()
            
            return True
        else:
            logger.error("❌ Threads 게시 실패")
            return False
            
    except Exception as e:
        logger.error(f"❌ 게시 중 오류 발생: {e}")
        return False


async def main():
    """메인 실행 함수"""
    logger.info("🚀 CU 신상품 자동 게시 작업 시작")
    logger.info(f"⏰ 실행 시간: {asyncio.get_event_loop().time()}")
    
    # 데이터베이스 초기화
    init_db()
    
    try:
        # 1단계: 크롤링 및 저장
        saved_count = await crawl_and_save()
        
        # 2단계: 상품 선택
        product = select_product()
        
        if not product:
            logger.warning("⚠️  게시할 상품이 없어 종료합니다")
            return
        
        # 3단계: Threads 게시
        success = await post_to_threads(product)
        
        if success:
            logger.info("=" * 50)
            logger.info("✅ 모든 작업 완료!")
            logger.info("=" * 50)
        else:
            logger.error("=" * 50)
            logger.error("❌ 게시 작업 실패")
            logger.error("=" * 50)
            sys.exit(1)
            
    except Exception as e:
        logger.error(f"❌ 작업 중 예외 발생: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

