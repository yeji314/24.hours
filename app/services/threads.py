"""
Threads API 연동
Threads에 이미지와 텍스트를 게시합니다.
"""
import httpx
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class ThreadsAPI:
    """Threads API 클라이언트"""
    
    # Threads Graph API 엔드포인트
    GRAPH_API_URL = "https://graph.threads.net/v1.0"
    
    def __init__(self, access_token: str, user_id: str):
        """
        Args:
            access_token: Threads API 액세스 토큰
            user_id: Threads 사용자 ID
        """
        self.access_token = access_token
        self.user_id = user_id
        self.headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
    
    async def create_media_container(
        self,
        text: str,
        image_url: Optional[str] = None
    ) -> Optional[str]:
        """
        미디어 컨테이너 생성 (1단계)
        
        Args:
            text: 게시글 텍스트
            image_url: 이미지 URL (옵션)
        
        Returns:
            컨테이너 ID (실패 시 None)
        """
        try:
            url = f"{self.GRAPH_API_URL}/{self.user_id}/threads"
            
            params = {
                "media_type": "IMAGE" if image_url else "TEXT",
                "text": text,
                "access_token": self.access_token
            }
            
            if image_url:
                params["image_url"] = image_url
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                container_id = data.get("id")
                
                if container_id:
                    logger.info(f"컨테이너 생성 성공: {container_id}")
                    return container_id
                else:
                    logger.error("컨테이너 ID를 받지 못했습니다")
                    return None
                    
        except httpx.HTTPError as e:
            logger.error(f"컨테이너 생성 HTTP 오류: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"응답 내용: {e.response.text}")
            return None
        except Exception as e:
            logger.error(f"컨테이너 생성 실패: {e}")
            return None
    
    async def publish_container(self, container_id: str) -> Optional[str]:
        """
        컨테이너 게시 (2단계)
        
        Args:
            container_id: 생성된 컨테이너 ID
        
        Returns:
            게시물 ID (실패 시 None)
        """
        try:
            url = f"{self.GRAPH_API_URL}/{self.user_id}/threads_publish"
            
            params = {
                "creation_id": container_id,
                "access_token": self.access_token
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                post_id = data.get("id")
                
                if post_id:
                    logger.info(f"게시 성공: {post_id}")
                    return post_id
                else:
                    logger.error("게시물 ID를 받지 못했습니다")
                    return None
                    
        except httpx.HTTPError as e:
            logger.error(f"게시 HTTP 오류: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"응답 내용: {e.response.text}")
            return None
        except Exception as e:
            logger.error(f"게시 실패: {e}")
            return None
    
    async def post(
        self,
        text: str,
        image_url: Optional[str] = None
    ) -> Optional[str]:
        """
        Threads에 게시 (전체 플로우)
        
        Args:
            text: 게시글 텍스트
            image_url: 이미지 URL (옵션)
        
        Returns:
            게시물 ID (실패 시 None)
        """
        logger.info("Threads 게시 시작")
        
        # 1단계: 컨테이너 생성
        container_id = await self.create_media_container(text, image_url)
        if not container_id:
            logger.error("컨테이너 생성 실패로 게시 중단")
            return None
        
        # 2단계: 게시
        post_id = await self.publish_container(container_id)
        if not post_id:
            logger.error("게시 실패")
            return None
        
        logger.info(f"Threads 게시 완료: {post_id}")
        return post_id
    
    async def get_post_info(self, post_id: str) -> Optional[Dict[str, Any]]:
        """
        게시물 정보 조회
        
        Args:
            post_id: 게시물 ID
        
        Returns:
            게시물 정보 (실패 시 None)
        """
        try:
            url = f"{self.GRAPH_API_URL}/{post_id}"
            
            params = {
                "fields": "id,text,timestamp,media_type,media_url",
                "access_token": self.access_token
            }
            
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                logger.info(f"게시물 정보 조회 성공: {post_id}")
                return data
                
        except httpx.HTTPError as e:
            logger.error(f"게시물 조회 HTTP 오류: {e}")
            return None
        except Exception as e:
            logger.error(f"게시물 조회 실패: {e}")
            return None

