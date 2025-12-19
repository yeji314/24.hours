"""
크롤링 테스트 스크립트
CU 크롤러만 단독으로 테스트할 수 있습니다.
"""
import asyncio
import sys
from pathlib import Path

# 프로젝트 루트를 Python 경로에 추가
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.config import get_settings
from app.crawler.cu import CUCrawler
import logging

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def test_crawl():
    """크롤링 테스트"""
    logger.info("=== CU 크롤러 테스트 시작 ===")
    
    settings = get_settings()
    crawler = CUCrawler(settings.cu_url)
    
    # 크롤링 실행
    products = await crawler.crawl()
    
    if not products:
        logger.error("크롤링된 상품이 없습니다")
        return
    
    logger.info(f"\n총 {len(products)}개 상품 발견:")
    logger.info("=" * 80)
    
    for i, product in enumerate(products[:10], 1):  # 처음 10개만 출력
        logger.info(f"\n[{i}] {product['product_name']}")
        logger.info(f"    가격: {product.get('price', '미정')}")
        logger.info(f"    카테고리: {product.get('category', '없음')}")
        logger.info(f"    URL: {product.get('product_url', '없음')[:80]}...")
        logger.info(f"    이미지: {product.get('image_url', '없음')[:80]}...")
    
    if len(products) > 10:
        logger.info(f"\n... 외 {len(products) - 10}개 상품")
    
    logger.info("\n" + "=" * 80)
    logger.info("=== 크롤링 테스트 완료 ===")


if __name__ == "__main__":
    asyncio.run(test_crawl())

