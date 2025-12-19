# Threads API 토큰 발급 완전 가이드

## 📋 목차
1. [Threads API 현황](#threads-api-현황)
2. [토큰 발급 방법](#토큰-발급-방법)
3. [대안: Instagram API](#대안-instagram-api)
4. [테스트 모드](#테스트-모드)

---

## 🔍 Threads API 현황

### ⚠️ 2024년 12월 기준
Threads API는 **제한된 베타** 상태입니다:
- Meta는 2024년 중반에 Threads API를 발표했습니다
- 현재는 일부 개발자에게만 액세스 권한 부여
- 일반 공개 예정이지만 정확한 날짜 미정

### 📊 확인 방법
1. https://developers.facebook.com/docs/threads 방문
2. API 문서가 완전히 공개되어 있는지 확인
3. "Request Access" 또는 "Apply for Beta" 버튼이 있는지 확인

---

## 🔑 토큰 발급 방법

### 방법 1: Meta for Developers (공식)

#### Step 1: 개발자 계정 생성
```
1. https://developers.facebook.com/ 접속
2. Facebook 계정으로 로그인
3. 개발자 등록 완료
```

#### Step 2: 앱 생성
```
1. "My Apps" > "Create App" 클릭
2. Use Case 선택: "Other"
3. 앱 이름: "CU Product Bot" (원하는 이름)
4. 연락 이메일 입력
5. 앱 생성 완료
```

#### Step 3: Threads 제품 추가
```
1. 앱 대시보드에서 "Add Product" 찾기
2. "Threads" 검색
3. "Set Up" 클릭
```

#### Step 4: Access Token 생성
```
1. Threads > Tools > Access Token Generator
2. 권한 선택:
   - threads_basic
   - threads_content_publish
3. "Generate Token" 클릭
4. 토큰 복사 및 안전하게 저장
```

#### Step 5: 장기 토큰으로 교환
단기 토큰(1-2시간)을 장기 토큰(60일)으로 교환:

```bash
curl -X GET \
  "https://graph.threads.net/access_token?\
grant_type=th_exchange_token&\
client_secret=YOUR_APP_SECRET&\
access_token=YOUR_SHORT_LIVED_TOKEN"
```

응답:
```json
{
  "access_token": "장기_토큰",
  "token_type": "bearer",
  "expires_in": 5184000  // 60일
}
```

---

## 🔄 대안: Instagram Graph API

Threads API가 사용 불가능한 경우, Instagram을 대신 사용할 수 있습니다.

### Instagram API 설정

1. **Instagram Business 계정 필요**
   - Instagram 프로필을 비즈니스 계정으로 전환
   - Facebook 페이지와 연결

2. **Facebook 앱에서 Instagram 제품 추가**
   - 앱 대시보드 > Add Product > Instagram
   - Instagram Basic Display 또는 Instagram Graph API 선택

3. **Access Token 발급**
   ```bash
   # Instagram User Access Token
   curl -X GET \
     "https://graph.facebook.com/v18.0/oauth/access_token?\
   grant_type=fb_exchange_token&\
   client_id=YOUR_APP_ID&\
   client_secret=YOUR_APP_SECRET&\
   fb_exchange_token=YOUR_SHORT_TOKEN"
   ```

4. **코드 수정** (Instagram용으로 변경)
   - `app/services/threads.py`를 `app/services/instagram.py`로 복사
   - API 엔드포인트를 Instagram Graph API로 변경

### Instagram 게시 코드 예시

```python
# Instagram Container API
async def create_media_container(self, caption: str, image_url: str):
    url = f"https://graph.facebook.com/v18.0/{self.instagram_account_id}/media"
    
    params = {
        "image_url": image_url,
        "caption": caption,
        "access_token": self.access_token
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, params=params)
        data = response.json()
        return data.get("id")

async def publish_media(self, creation_id: str):
    url = f"https://graph.facebook.com/v18.0/{self.instagram_account_id}/media_publish"
    
    params = {
        "creation_id": creation_id,
        "access_token": self.access_token
    }
    
    async with httpx.AsyncClient() as client:
        response = await client.post(url, params=params)
        data = response.json()
        return data.get("id")
```

---

## 🧪 테스트 모드 (토큰 없이 개발)

API 토큰을 받기 전에 시스템을 테스트하려면:

### 1. Mock 모드 활성화

`.env` 파일에 추가:
```env
THREADS_ACCESS_TOKEN=mock_token_for_testing
THREADS_USER_ID=mock_user_id
MOCK_MODE=true
```

### 2. Mock Threads API 클라이언트 생성

`app/services/threads_mock.py` 파일 생성:
```python
class MockThreadsAPI:
    """테스트용 Mock Threads API"""
    
    async def post(self, text: str, image_url: str = None):
        logger.info("🧪 MOCK MODE: 게시 시뮬레이션")
        logger.info(f"텍스트: {text}")
        logger.info(f"이미지: {image_url}")
        
        # 가짜 post_id 반환
        import uuid
        mock_post_id = f"mock_{uuid.uuid4().hex[:8]}"
        
        logger.info(f"✅ Mock 게시 성공: {mock_post_id}")
        return mock_post_id
```

### 3. 조건부로 Mock 사용

`scripts/daily_job.py` 수정:
```python
from app.config import get_settings

settings = get_settings()

if settings.environment == "development" or getattr(settings, 'mock_mode', False):
    from app.services.threads_mock import MockThreadsAPI as ThreadsAPI
else:
    from app.services.threads import ThreadsAPI
```

---

## 🔒 토큰 보안

### GitHub Secrets 설정
```bash
# GitHub CLI 사용
gh secret set THREADS_ACCESS_TOKEN
gh secret set THREADS_USER_ID

# 또는 웹 UI에서:
# Settings > Secrets and variables > Actions > New repository secret
```

### 로컬 개발 시 주의사항
- `.env` 파일을 절대 Git에 커밋하지 마세요
- `.gitignore`에 `.env`가 포함되어 있는지 확인
- 토큰을 코드에 하드코딩하지 마세요

---

## 📞 도움이 필요한 경우

### Threads API 액세스 신청
- Meta for Developers 커뮤니티: https://developers.facebook.com/community/
- 이메일: opensource@meta.com

### API 문서
- Threads API: https://developers.facebook.com/docs/threads
- Instagram Graph API: https://developers.facebook.com/docs/instagram-api

---

## ✅ 체크리스트

토큰 발급 완료 확인:

- [ ] Meta 개발자 계정 생성
- [ ] Facebook 앱 생성
- [ ] Threads 또는 Instagram 제품 추가
- [ ] Access Token 발급
- [ ] 장기 토큰으로 교환 (선택)
- [ ] User ID 확인
- [ ] `.env` 파일에 저장
- [ ] 로컬에서 테스트 성공
- [ ] GitHub Secrets 설정 (배포 시)

---

**마지막 업데이트**: 2024년 12월

