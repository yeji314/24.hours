"""
Threads API Mock 클라이언트
실제 API 토큰 없이 로컬 테스트를 위한 가짜 클라이언트
"""
import logging
import uuid
from typing import Optional

logger = logging.getLogger(__name__)


class MockThreadsAPI:
    """테스트용 Mock Threads API 클라이언트"""
    
    def __init__(self, access_token: str, user_id: str):
        """
        Args:
            access_token: (사용하지 않음, 호환성을 위해 존재)
            user_id: (사용하지 않음, 호환성을 위해 존재)
        """
        self.access_token = access_token
        self.user_id = user_id
        logger.warning("🧪 MOCK MODE: Mock Threads API 클라이언트 사용 중")
    
    async def create_media_container(
        self,
        text: str,
        image_url: Optional[str] = None
    ) -> Optional[str]:
        """가짜 미디어 컨테이너 생성"""
        container_id = f"mock_container_{uuid.uuid4().hex[:8]}"
        logger.info(f"🧪 Mock: 컨테이너 생성 시뮬레이션 - {container_id}")
        return container_id
    
    async def publish_container(self, container_id: str) -> Optional[str]:
        """가짜 게시물 발행"""
        post_id = f"mock_post_{uuid.uuid4().hex[:8]}"
        logger.info(f"🧪 Mock: 게시 시뮬레이션 - {post_id}")
        return post_id
    
    async def post(
        self,
        text: str,
        image_url: Optional[str] = None
    ) -> Optional[str]:
        """
        가짜 Threads 게시 (전체 플로우)
        
        실제 API 호출 없이 성공한 것처럼 동작합니다.
        """
        logger.info("=" * 60)
        logger.info("🧪 MOCK MODE: Threads 게시 시뮬레이션")
        logger.info("=" * 60)
        logger.info(f"📝 텍스트:\n{text}\n")
        logger.info(f"🖼️  이미지: {image_url or '없음'}")
        logger.info("-" * 60)
        
        # 가짜 게시물 ID 생성
        mock_post_id = f"mock_post_{uuid.uuid4().hex[:8]}"
        
        logger.info(f"✅ Mock 게시 성공!")
        logger.info(f"📌 게시물 ID: {mock_post_id}")
        logger.info("=" * 60)
        
        return mock_post_id
    
    async def get_post_info(self, post_id: str) -> Optional[dict]:
        """가짜 게시물 정보 조회"""
        logger.info(f"🧪 Mock: 게시물 정보 조회 - {post_id}")
        return {
            "id": post_id,
            "text": "Mock post content",
            "timestamp": "2024-12-19T00:00:00Z",
            "media_type": "IMAGE"
        }

