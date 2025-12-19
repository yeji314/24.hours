"""
CU 편의점 신상품 크롤러
공식 웹사이트에서 신상품 정보를 수집합니다.
"""
import httpx
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class CUCrawler:
    """CU 신상품 크롤러"""
    
    def __init__(self, base_url: str):
        """
        Args:
            base_url: CU 신상품 페이지 URL
        """
        self.base_url = base_url
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
    
    async def fetch_html(self) -> Optional[str]:
        """웹페이지 HTML 가져오기"""
        try:
            async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
                response = await client.get(self.base_url, headers=self.headers)
                response.raise_for_status()
                logger.info(f"CU 페이지 로드 성공: {self.base_url}")
                return response.text
        except httpx.HTTPError as e:
            logger.error(f"HTTP 요청 실패: {e}")
            return None
        except Exception as e:
            logger.error(f"페이지 로드 실패: {e}")
            return None
    
    def parse_products(self, html: str) -> List[Dict[str, Optional[str]]]:
        """
        HTML에서 상품 정보 파싱
        
        Returns:
            상품 정보 리스트 (dict)
            - product_name: 상품명
            - price: 가격
            - category: 카테고리
            - image_url: 이미지 URL
            - product_url: 상품 상세 URL
        """
        try:
            soup = BeautifulSoup(html, "lxml")
            products = []
            
            # CU 웹사이트 구조에 맞춘 선택자
            # 실제 구조: <ul class="prodListWrap"> 안에 <li> 항목들
            product_items = soup.select("ul.prodListWrap li")
            
            if not product_items:
                logger.warning("상품 목록을 찾을 수 없습니다. 선택자를 확인하세요.")
                return []
            
            logger.info(f"발견된 상품 수: {len(product_items)}")
            
            for item in product_items:
                try:
                    # 상품명 추출
                    name_elem = item.select_one("div.prodName, .prod_name, .name")
                    product_name = name_elem.get_text(strip=True) if name_elem else None
                    
                    if not product_name:
                        continue
                    
                    # 가격 추출
                    price_elem = item.select_one("div.prodPrice, .prod_price, .price")
                    price = price_elem.get_text(strip=True) if price_elem else None
                    
                    # 카테고리 추출
                    category_elem = item.select_one("div.category, .prodCategory")
                    category = category_elem.get_text(strip=True) if category_elem else "신상품"
                    
                    # 이미지 URL 추출
                    img_elem = item.select_one("img")
                    image_url = None
                    if img_elem:
                        image_url = img_elem.get("src") or img_elem.get("data-src")
                        if image_url and not image_url.startswith("http"):
                            # 상대 경로면 절대 경로로 변환
                            image_url = f"https://cu.bgfretail.com{image_url}"
                    
                    # 상품 URL 추출
                    link_elem = item.select_one("a")
                    product_url = None
                    if link_elem:
                        product_url = link_elem.get("href")
                        if product_url:
                            if not product_url.startswith("http"):
                                product_url = f"https://cu.bgfretail.com{product_url}"
                        else:
                            # href가 없으면 상품명으로 고유 URL 생성
                            product_url = f"https://cu.bgfretail.com/product/{product_name.replace(' ', '_')}"
                    else:
                        # 링크가 없으면 상품명으로 고유 URL 생성
                        product_url = f"https://cu.bgfretail.com/product/{product_name.replace(' ', '_')}"
                    
                    product = {
                        "product_name": product_name,
                        "price": price,
                        "category": category,
                        "image_url": image_url,
                        "product_url": product_url
                    }
                    
                    products.append(product)
                    logger.debug(f"상품 파싱 성공: {product_name}")
                    
                except Exception as e:
                    logger.warning(f"개별 상품 파싱 실패: {e}")
                    continue
            
            logger.info(f"총 {len(products)}개 상품 파싱 완료")
            return products
            
        except Exception as e:
            logger.error(f"HTML 파싱 실패: {e}")
            return []
    
    async def crawl(self) -> List[Dict[str, Optional[str]]]:
        """
        전체 크롤링 실행
        
        Returns:
            상품 정보 리스트
        """
        logger.info("CU 신상품 크롤링 시작")
        
        html = await self.fetch_html()
        if not html:
            logger.error("HTML을 가져올 수 없습니다")
            return []
        
        products = self.parse_products(html)
        
        if not products:
            logger.warning("파싱된 상품이 없습니다")
        
        return products


# 향후 확장을 위한 크롤러 인터페이스
class BaseCrawler:
    """크롤러 베이스 클래스 (향후 GS25, 세븐일레븐 추가용)"""
    
    async def fetch_html(self) -> Optional[str]:
        """HTML 가져오기 (구현 필요)"""
        raise NotImplementedError
    
    def parse_products(self, html: str) -> List[Dict[str, Optional[str]]]:
        """상품 정보 파싱 (구현 필요)"""
        raise NotImplementedError
    
    async def crawl(self) -> List[Dict[str, Optional[str]]]:
        """전체 크롤링 실행 (구현 필요)"""
        raise NotImplementedError

