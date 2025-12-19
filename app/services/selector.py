"""
게시할 상품 선택 로직
아직 게시되지 않은 상품 중에서 오늘 게시할 상품을 선택합니다.
"""
from typing import Optional
import random
import logging
from sqlalchemy.orm import Session

from app.db.database import ProductRepository
from app.db.models import Product

logger = logging.getLogger(__name__)


class ProductSelector:
    """상품 선택 로직"""
    
    def __init__(self, db: Session):
        self.db = db
        self.repo = ProductRepository(db)
    
    def select_daily_product(self, strategy: str = "random") -> Optional[Product]:
        """
        오늘 게시할 상품 선택
        
        Args:
            strategy: 선택 전략
                - "random": 무작위 선택 (기본값)
                - "oldest": 가장 오래된 상품
                - "newest": 가장 최근 상품
        
        Returns:
            선택된 상품 (없으면 None)
        """
        unposted = self.repo.get_unposted_products()
        
        if not unposted:
            logger.warning("게시할 수 있는 상품이 없습니다")
            return None
        
        logger.info(f"게시 가능한 상품 수: {len(unposted)}")
        
        # 전략에 따라 선택
        if strategy == "random":
            selected = random.choice(unposted)
            logger.info(f"무작위 선택: {selected.product_name}")
        elif strategy == "oldest":
            selected = min(unposted, key=lambda p: p.collected_date)
            logger.info(f"가장 오래된 상품 선택: {selected.product_name}")
        elif strategy == "newest":
            selected = max(unposted, key=lambda p: p.collected_date)
            logger.info(f"가장 최근 상품 선택: {selected.product_name}")
        else:
            logger.warning(f"알 수 없는 전략: {strategy}, 무작위로 선택")
            selected = random.choice(unposted)
        
        return selected
    
    def get_unposted_count(self) -> int:
        """게시되지 않은 상품 수 반환"""
        count = self.repo.count_unposted()
        logger.info(f"미게시 상품 수: {count}")
        return count

