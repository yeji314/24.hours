# 🏪 CU 신상품 자동 게시 시스템

CU 편의점의 신상품을 자동으로 수집하고 Threads에 하루 1회 자동으로 게시하는 MVP 시스템입니다.

## 📋 주요 기능

- ✅ CU 공식 웹사이트에서 신상품 정보 자동 크롤링
- ✅ SQLite 데이터베이스에 상품 정보 저장 및 중복 방지
- ✅ 매일 게시되지 않은 상품 중 1개 자동 선택
- ✅ Threads API를 통한 자동 게시 (이미지 + 텍스트)
- ✅ GitHub Actions 기반 하루 1회 자동 실행
- ✅ FastAPI 기반 로컬 모니터링 API

## 🏗️ 기술 스택

- **언어**: Python 3.11
- **웹 프레임워크**: FastAPI
- **크롤링**: httpx + BeautifulSoup4
- **데이터베이스**: SQLite + SQLAlchemy
- **자동화**: GitHub Actions
- **API**: Threads Graph API

## 📁 프로젝트 구조

```
.
├── app/
│   ├── main.py              # FastAPI 메인 애플리케이션
│   ├── config.py            # 환경 설정
│   ├── crawler/
│   │   └── cu.py            # CU 크롤러
│   ├── db/
│   │   ├── database.py      # 데이터베이스 연결 및 CRUD
│   │   └── models.py        # SQLAlchemy 모델
│   └── services/
│       ├── selector.py      # 상품 선택 로직
│       ├── content.py       # 게시글 생성
│       └── threads.py       # Threads API 클라이언트
├── scripts/
│   └── daily_job.py         # 일일 실행 스크립트
├── .github/workflows/
│   └── daily.yml            # GitHub Actions 워크플로우
├── requirements.txt         # Python 패키지 목록
└── README.md
```

## 🚀 빠른 시작 (토큰 없이도 가능!)

### ⚡ 5분 안에 시작하기 (권장)

**Windows 사용자:**
```cmd
start.bat
```

**Linux/Mac 사용자:**
```bash
chmod +x start.sh
./start.sh
```

자동으로 환경 설정 + Mock 모드로 전체 시스템 테스트!

📖 **자세한 내용**: [토큰 없이 시작하기 가이드](docs/QUICK_START_NO_TOKEN.md)

---

## 🔧 수동 설치 및 실행

### 1. 저장소 클론

```bash
git clone <repository-url>
cd 24hours
```

### 2. Python 가상환경 생성

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 패키지 설치

```bash
pip install -r requirements.txt
```

### 4. 환경 변수 설정

루트 디렉토리에 `.env` 파일을 생성하고 다음 내용을 입력하세요:

```env
# Threads API 설정
THREADS_ACCESS_TOKEN=your_threads_access_token_here
THREADS_USER_ID=your_threads_user_id_here

# 데이터베이스 설정
DATABASE_PATH=./products.db

# 크롤링 설정
CU_URL=https://cu.bgfretail.com/product/product.do?category=product&depth2=6&sf=N

# 환경 설정
ENVIRONMENT=production
```

### 5. 로컬 실행

#### FastAPI 서버 실행 (모니터링)

```bash
python app/main.py
```

또는

```bash
uvicorn app.main:app --reload
```

서버가 실행되면 http://localhost:8000 에서 API를 확인할 수 있습니다.

#### 일일 작업 수동 실행

```bash
python scripts/daily_job.py
```

## 🔧 Threads API 토큰 발급

### 옵션 1: Mock 모드로 먼저 테스트 (권장)
```env
MOCK_MODE=true
THREADS_ACCESS_TOKEN=mock_token
THREADS_USER_ID=mock_user
```

실제 API 호출 없이 전체 시스템을 테스트할 수 있습니다!

### 옵션 2: 실제 Threads API 토큰 발급

**📚 상세 가이드**: [THREADS_API_SETUP.md](docs/THREADS_API_SETUP.md)

**간단 요약**:
1. [Meta for Developers](https://developers.facebook.com/)에 접속
2. 앱 생성 및 Threads API 권한 요청
3. Access Token 발급
4. User ID 확인
5. `.env` 파일에 실제 토큰 설정

⚠️ **참고**: Threads API는 현재 제한된 베타 상태입니다. Mock 모드로 먼저 시스템을 테스트하세요.

## 🤖 GitHub Actions 설정

### 1. Repository Secrets 설정

GitHub 저장소의 Settings > Secrets and variables > Actions에서 다음 시크릿을 추가하세요:

- `THREADS_ACCESS_TOKEN`: Threads API 액세스 토큰
- `THREADS_USER_ID`: Threads 사용자 ID

### 2. 워크플로우 실행

- **자동 실행**: 매일 UTC 00:00 (한국 시간 09:00)에 자동 실행됩니다
- **수동 실행**: Actions 탭에서 "Daily CU Product Post" 워크플로우를 수동으로 실행할 수 있습니다

### 3. 실행 결과 확인

Actions 탭에서 워크플로우 실행 로그를 확인할 수 있습니다.

## 📊 API 엔드포인트

### GET /
홈페이지 (시스템 정보)

### GET /health
헬스 체크

### GET /products
상품 목록 조회

**쿼리 파라미터**:
- `limit`: 조회할 상품 수 (기본값: 20)
- `unposted_only`: true로 설정 시 게시되지 않은 상품만 조회

**예시**:
```bash
curl http://localhost:8000/products?limit=10
curl http://localhost:8000/products?unposted_only=true
```

### GET /products/{product_id}
특정 상품 상세 정보 조회

**예시**:
```bash
curl http://localhost:8000/products/1
```

### GET /stats
통계 정보 (전체/게시/미게시 상품 수)

**예시**:
```bash
curl http://localhost:8000/stats
```

## 🗂️ 데이터베이스 스키마

### products 테이블

| 컬럼명 | 타입 | 설명 |
|--------|------|------|
| id | INTEGER | 기본 키 (자동 증가) |
| product_name | STRING | 상품명 |
| price | STRING | 가격 (nullable) |
| category | STRING | 카테고리 (nullable) |
| image_url | STRING | 이미지 URL (nullable) |
| product_url | STRING | 상품 URL (unique) |
| collected_date | DATETIME | 수집 일시 |
| is_posted | BOOLEAN | 게시 여부 |
| posted_at | DATETIME | 게시 일시 (nullable) |
| post_content | STRING | 게시된 콘텐츠 (nullable) |
| threads_post_id | STRING | Threads 게시물 ID (nullable) |

## 📝 게시글 포맷

```
🆕 CU 신상 출시!

{상품명}

💰 가격: {가격}

👉 CU에서 만나보세요

#CU #CU신상 #편의점신상 #편의점 #신상품
```

## 🔍 크롤링 로직 커스터마이징

`app/crawler/cu.py`의 `parse_products` 메서드에서 CSS 선택자를 수정할 수 있습니다:

```python
# 상품 목록
product_items = soup.select("ul.prodListWrap li")

# 상품명
name_elem = item.select_one("div.prodName")

# 가격
price_elem = item.select_one("div.prodPrice")
```

실제 CU 웹사이트 구조에 맞게 선택자를 조정하세요.

## 🔄 향후 확장 가능성

### 다른 편의점 추가

`app/crawler/` 디렉토리에 새로운 크롤러를 추가할 수 있습니다:

```python
# app/crawler/gs25.py
from app.crawler.cu import BaseCrawler

class GS25Crawler(BaseCrawler):
    # GS25 전용 크롤링 로직 구현
    pass
```

### 선택 전략 변경

`scripts/daily_job.py`에서 상품 선택 전략을 변경할 수 있습니다:

```python
# 무작위 선택
product = selector.select_daily_product(strategy="random")

# 가장 오래된 상품 선택
product = selector.select_daily_product(strategy="oldest")

# 가장 최근 상품 선택
product = selector.select_daily_product(strategy="newest")
```

## 🐛 트러블슈팅

### 크롤링 실패

- CU 웹사이트 구조가 변경되었을 수 있습니다
- `app/crawler/cu.py`의 CSS 선택자를 확인하세요
- 로그에서 오류 메시지를 확인하세요

### Threads 게시 실패

- API 토큰이 올바른지 확인하세요
- 토큰이 만료되지 않았는지 확인하세요
- Threads API 권한이 있는지 확인하세요
- 이미지 URL이 유효한지 확인하세요

### GitHub Actions 실패

- Repository Secrets가 올바르게 설정되었는지 확인하세요
- Actions 로그에서 상세한 오류 메시지를 확인하세요

## 📜 라이선스

MIT License

## 👥 기여

이슈와 풀 리퀘스트는 언제나 환영합니다!

## 📧 문의

프로젝트에 대한 문의사항이 있으시면 이슈를 생성해주세요.

---

**Made with ❤️ by Senior Backend Engineer**

