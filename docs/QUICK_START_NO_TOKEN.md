# 🚀 토큰 없이 바로 시작하기 (5분 완성)

**Threads API 토큰이 없어도 괜찮습니다!** Mock 모드로 전체 시스템을 테스트할 수 있습니다.

---

## ⚡ Windows 사용자

### 1단계: 자동 실행 스크립트 사용

```cmd
start.bat
```

프로그램이 자동으로:
- ✅ 가상환경 생성
- ✅ 패키지 설치
- ✅ Mock 모드 .env 파일 생성
- ✅ 메뉴 표시

### 2단계: 메뉴에서 선택

```
1. 크롤링 테스트        → CU 웹사이트에서 신상품 수집 테스트
2. 데이터베이스 테스트   → SQLite 저장/조회 테스트
3. 전체 실행 (Mock)     → 크롤링 → 선택 → 게시 시뮬레이션
4. FastAPI 서버         → API 서버 시작 (모니터링)
```

---

## ⚡ Linux/Mac 사용자

### 1단계: 실행 권한 부여
```bash
chmod +x start.sh
```

### 2단계: 자동 실행
```bash
./start.sh
```

---

## 📋 수동 실행 (모든 OS)

### 1단계: 환경 설정
```bash
# 가상환경 생성
python -m venv venv

# 활성화
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 패키지 설치
pip install -r requirements.txt
```

### 2단계: Mock 모드 .env 생성
`.env` 파일을 생성하고 다음 내용을 입력:

```env
MOCK_MODE=true
ENVIRONMENT=development
THREADS_ACCESS_TOKEN=mock_token
THREADS_USER_ID=mock_user
DATABASE_PATH=./products.db
CU_URL=https://cu.bgfretail.com/product/product.do?category=product&depth2=6&sf=N
```

### 3단계: 테스트 실행

```bash
# 크롤링 테스트
python scripts/test_crawl.py

# 데이터베이스 테스트
python scripts/test_db.py

# 전체 실행 (Mock 모드)
python scripts/daily_job.py
```

---

## 🎯 Mock 모드에서 무슨 일이?

### Mock 모드는:
- ✅ 실제로 CU 웹사이트 크롤링 **실행**
- ✅ 데이터베이스에 상품 **저장**
- ✅ 오늘의 상품 **선택**
- ✅ 게시글 텍스트 **생성**
- ⚠️ **Threads 게시만 시뮬레이션** (실제 게시 안 함)

### 실행 결과 예시:
```
===== 1단계: CU 신상품 크롤링 시작 =====
✅ 총 24개 상품 중 15개 신규 저장

===== 2단계: 오늘의 상품 선택 =====
✅ 선택된 상품: 달콤짭짤 허니버터칩
   가격: 1,500원
   카테고리: 과자

===== 3단계: Threads 게시 =====
🧪 MOCK MODE: Threads 게시 시뮬레이션
📝 텍스트:
🆕 CU 신상 출시!

달콤짭짤 허니버터칩

💰 가격: 1,500원

👉 CU에서 만나보세요

#CU #CU신상 #편의점신상 #편의점 #신상품

✅ Mock 게시 성공!
📌 게시물 ID: mock_post_a7f3e8d2

✅ 모든 작업 완료!
```

---

## 🔄 실제 Threads 게시로 전환

Mock 모드 테스트 후 실제 게시하려면:

### 1단계: Threads API 토큰 발급
[docs/THREADS_API_SETUP.md](./THREADS_API_SETUP.md) 참고

### 2단계: .env 파일 수정
```env
# Mock 모드 비활성화
MOCK_MODE=false
ENVIRONMENT=production

# 실제 토큰으로 교체
THREADS_ACCESS_TOKEN=your_real_token_here
THREADS_USER_ID=your_real_user_id_here
```

### 3단계: 다시 실행
```bash
python scripts/daily_job.py
```

이제 실제로 Threads에 게시됩니다! 🎉

---

## 🌐 FastAPI 모니터링

### 서버 시작
```bash
python app/main.py
```

### 접속
- **API 문서**: http://localhost:8000/docs
- **상품 목록**: http://localhost:8000/products
- **통계**: http://localhost:8000/stats
- **미게시 상품**: http://localhost:8000/products?unposted_only=true

---

## 📊 데이터베이스 확인

### SQLite DB 위치
```
products.db
```

### 직접 확인 (SQLite 클라이언트)
```bash
# SQLite 설치 후
sqlite3 products.db

# 테이블 확인
.tables

# 상품 조회
SELECT * FROM products;

# 미게시 상품 수
SELECT COUNT(*) FROM products WHERE is_posted = 0;
```

---

## ❓ FAQ

### Q: Mock 모드에서 실제로 크롤링을 하나요?
**A:** 네! 실제로 CU 웹사이트를 크롤링하고 DB에 저장합니다. Threads 게시만 시뮬레이션합니다.

### Q: 데이터베이스는 어디에 저장되나요?
**A:** 프로젝트 루트의 `products.db` 파일에 저장됩니다.

### Q: CU 웹사이트가 변경되면?
**A:** `app/crawler/cu.py`의 CSS 선택자를 업데이트하세요. 자세한 내용은 개발 문서 참고.

### Q: GitHub Actions에서도 Mock 모드를 쓸 수 있나요?
**A:** 가능하지만 권장하지 않습니다. GitHub Actions는 실제 게시용입니다.

---

## ✅ 체크리스트

- [ ] `start.bat` (Windows) 또는 `start.sh` (Linux/Mac) 실행
- [ ] 크롤링 테스트 성공
- [ ] 데이터베이스 테스트 성공
- [ ] 전체 파이프라인 실행 성공 (Mock)
- [ ] FastAPI 서버 접속 확인
- [ ] `products.db` 파일 생성 확인
- [ ] 실제 Threads 토큰 발급 (옵션)
- [ ] 실제 게시 테스트 (옵션)

---

**🎉 축하합니다!** 이제 시스템의 모든 부분을 테스트했습니다!

다음 단계: [THREADS_API_SETUP.md](./THREADS_API_SETUP.md)에서 실제 API 토큰 발급 방법 확인

