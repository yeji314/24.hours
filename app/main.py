"""
FastAPI 메인 애플리케이션
로컬 테스트 및 모니터링을 위한 API 엔드포인트 제공
"""
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import logging

from app.db.database import init_db, get_db, ProductRepository
from app.db.models import Product
from app.config import get_settings

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# FastAPI 앱 초기화
app = FastAPI(
    title="CU 신상품 자동 게시 시스템",
    description="CU 편의점 신상품을 수집하고 Threads에 자동 게시합니다",
    version="1.0.0"
)

settings = get_settings()

# 시작 시 데이터베이스 초기화
@app.on_event("startup")
async def startup_event():
    """애플리케이션 시작 시 실행"""
    init_db()
    logger.info("FastAPI 애플리케이션 시작")


@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": "CU 신상품 자동 게시 시스템",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """헬스 체크"""
    return {"status": "healthy"}


@app.get("/products", response_model=List[dict])
async def get_products(
    limit: int = 20,
    unposted_only: bool = False,
    db: Session = Depends(get_db)
):
    """
    상품 목록 조회
    
    Args:
        limit: 조회할 상품 수 (기본 20)
        unposted_only: True면 게시되지 않은 상품만 조회
    """
    repo = ProductRepository(db)
    
    if unposted_only:
        products = repo.get_unposted_products()
    else:
        products = repo.get_all_products(limit=limit)
    
    return [
        {
            "id": p.id,
            "product_name": p.product_name,
            "price": p.price,
            "category": p.category,
            "image_url": p.image_url,
            "product_url": p.product_url,
            "collected_date": p.collected_date.isoformat(),
            "is_posted": p.is_posted,
            "posted_at": p.posted_at.isoformat() if p.posted_at else None
        }
        for p in products
    ]


@app.get("/products/{product_id}")
async def get_product(product_id: int, db: Session = Depends(get_db)):
    """특정 상품 조회"""
    repo = ProductRepository(db)
    product = repo.get_product_by_id(product_id)
    
    if not product:
        raise HTTPException(status_code=404, detail="상품을 찾을 수 없습니다")
    
    return {
        "id": product.id,
        "product_name": product.product_name,
        "price": product.price,
        "category": product.category,
        "image_url": product.image_url,
        "product_url": product.product_url,
        "collected_date": product.collected_date.isoformat(),
        "is_posted": product.is_posted,
        "posted_at": product.posted_at.isoformat() if product.posted_at else None,
        "post_content": product.post_content,
        "threads_post_id": product.threads_post_id
    }


@app.get("/stats")
async def get_stats(db: Session = Depends(get_db)):
    """통계 정보"""
    repo = ProductRepository(db)
    
    all_products = repo.get_all_products(limit=1000)
    unposted_count = repo.count_unposted()
    posted_count = len([p for p in all_products if p.is_posted])
    
    return {
        "total_products": len(all_products),
        "posted_count": posted_count,
        "unposted_count": unposted_count,
        "post_rate": f"{(posted_count / len(all_products) * 100):.1f}%" if all_products else "0%"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

