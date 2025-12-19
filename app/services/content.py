"""
Threads 게시글 콘텐츠 생성
상품 정보를 기반으로 게시글 텍스트를 자동 생성합니다.
"""
from typing import Optional
import logging

logger = logging.getLogger(__name__)


class ContentGenerator:
    """게시글 콘텐츠 생성기"""
    
    @staticmethod
    def generate_post_text(
        product_name: str,
        price: Optional[str] = None,
        category: Optional[str] = None
    ) -> str:
        """
        Threads용 게시글 텍스트 생성
        
        Args:
            product_name: 상품명
            price: 가격 (옵션)
            category: 카테고리 (옵션)
        
        Returns:
            생성된 게시글 텍스트
        """
        # 기본 포맷
        lines = ["🆕 CU 신상 출시!"]
        lines.append(f"\n{product_name}")
        
        # 가격 정보 추가
        if price and price.strip():
            lines.append(f"\n💰 가격: {price}")
        
        # 카테고리 정보 추가 (옵션)
        if category and category.strip() and category != "신상품":
            lines.append(f"\n📦 카테고리: {category}")
        
        # 마무리 멘트
        lines.append("\n\n👉 CU에서 만나보세요")
        
        # 해시태그
        hashtags = ["#CU", "#CU신상", "#편의점신상", "#편의점", "#신상품"]
        lines.append("\n\n" + " ".join(hashtags))
        
        post_text = "".join(lines)
        
        logger.info(f"게시글 생성 완료: {product_name}")
        logger.debug(f"생성된 텍스트:\n{post_text}")
        
        return post_text
    
    @staticmethod
    def generate_post_text_simple(product_name: str, price: Optional[str] = None) -> str:
        """
        간단한 버전의 게시글 생성
        
        Args:
            product_name: 상품명
            price: 가격 (옵션)
        
        Returns:
            생성된 게시글 텍스트
        """
        if price:
            return f"🆕 CU 신상!\n{product_name}\n💰 {price}\n\n#CU #CU신상 #편의점신상"
        else:
            return f"🆕 CU 신상!\n{product_name}\n\n#CU #CU신상 #편의점신상"

