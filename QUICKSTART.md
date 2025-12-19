# 🚀 빠른 시작 가이드

## 1. 환경 설정 (5분)

### 1.1 저장소 클론
```bash
git clone <your-repo-url>
cd 24hours
```

### 1.2 가상환경 생성 및 패키지 설치
```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 패키지 설치
pip install -r requirements.txt
```

### 1.3 환경 변수 설정
```bash
# env.example을 .env로 복사
cp env.example .env

# .env 파일 편집 (Threads API 토큰 입력)
# THREADS_ACCESS_TOKEN=your_token_here
# THREADS_USER_ID=your_user_id_here
```

## 2. 로컬 테스트 (10분)

### 2.1 크롤링 테스트
```bash
python scripts/test_crawl.py
```
✅ CU 웹사이트에서 신상품 목록을 정상적으로 가져오는지 확인

### 2.2 데이터베이스 테스트
```bash
python scripts/test_db.py
```
✅ SQLite 데이터베이스가 정상적으로 작동하는지 확인

### 2.3 전체 파이프라인 테스트
```bash
python scripts/daily_job.py
```
✅ 크롤링 → 저장 → 선택 → 게시 전체 플로우 테스트

## 3. FastAPI 서버 실행 (옵션)

```bash
python app/main.py
```

브라우저에서 http://localhost:8000 접속
- http://localhost:8000/docs : API 문서
- http://localhost:8000/products : 상품 목록
- http://localhost:8000/stats : 통계

## 4. GitHub Actions 설정 (5분)

### 4.1 저장소에 푸시
```bash
git add .
git commit -m "Initial commit"
git push origin main
```

### 4.2 GitHub Secrets 설정
1. GitHub 저장소 페이지 이동
2. Settings > Secrets and variables > Actions 클릭
3. New repository secret 클릭하여 추가:
   - `THREADS_ACCESS_TOKEN`: 발급받은 Threads API 토큰
   - `THREADS_USER_ID`: Threads 사용자 ID

### 4.3 워크플로우 확인
- Actions 탭에서 "Daily CU Product Post" 확인
- 매일 UTC 00:00 (한국 시간 09:00)에 자동 실행
- 수동 실행: Run workflow 버튼 클릭

## 5. 문제 해결

### ❌ 크롤링 실패
```bash
# CU 웹사이트 접속 확인
curl https://cu.bgfretail.com/product/product.do?category=product&depth2=6&sf=N

# 로그 확인
python scripts/test_crawl.py
```

**해결책**: CU 웹사이트 구조가 변경되었을 수 있습니다. `app/crawler/cu.py`의 CSS 선택자를 업데이트하세요.

### ❌ Threads 게시 실패
```bash
# 환경 변수 확인
python -c "from app.config import get_settings; s = get_settings(); print(f'Token: {s.threads_access_token[:10]}..., User ID: {s.threads_user_id}')"
```

**해결책**: 
1. `.env` 파일에 올바른 토큰이 있는지 확인
2. Threads API 토큰이 만료되지 않았는지 확인
3. API 권한이 있는지 확인

### ❌ GitHub Actions 실패
**해결책**:
1. Repository Secrets가 올바르게 설정되었는지 확인
2. Actions 로그에서 상세 오류 확인
3. 워크플로우 권한 확인 (Settings > Actions > General > Workflow permissions)

## 6. 다음 단계

### 📊 모니터링
- FastAPI 대시보드로 수집된 상품 확인
- GitHub Actions 로그로 실행 결과 확인

### 🎨 커스터마이징
- `app/services/content.py`: 게시글 포맷 변경
- `app/services/selector.py`: 상품 선택 전략 변경
- `.github/workflows/daily.yml`: 실행 시간 변경

### 🔄 확장
- GS25, 세븐일레븐 크롤러 추가
- 카테고리별 필터링
- 가격대별 선택 로직
- 이미지 처리 개선

---

**축하합니다! 🎉** 이제 CU 신상품 자동 게시 시스템이 작동합니다!

