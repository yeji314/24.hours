"""
애플리케이션 설정 관리
환경변수를 로드하고 전역 설정을 제공합니다.
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """애플리케이션 설정 클래스"""
    
    # Threads API 설정
    threads_access_token: str = ""
    threads_user_id: str = ""
    
    # 데이터베이스 설정
    database_path: str = "./products.db"
    
    # 크롤링 설정
    cu_url: str = "https://cu.bgfretail.com/product/product.do?category=product&depth2=6&sf=N"
    
    # 환경 설정
    environment: str = "production"
    mock_mode: bool = False  # True로 설정하면 Mock API 사용
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """설정 싱글톤 인스턴스 반환"""
    return Settings()

