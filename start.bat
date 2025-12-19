@echo off
chcp 65001 > nul
echo ========================================
echo 🚀 CU 신상품 자동 게시 시스템 시작
echo ========================================
echo.

REM 가상환경 확인
if not exist venv (
    echo 📦 가상환경 생성 중...
    python -m venv venv
)

REM 가상환경 활성화
echo 🔧 가상환경 활성화 중...
call venv\Scripts\activate.bat

REM 패키지 설치
echo 📥 패키지 설치 중...
pip install -q -r requirements.txt

REM .env 파일 확인
if not exist .env (
    echo ⚠️  .env 파일이 없습니다.
    echo 📝 Mock 모드로 .env 파일 생성 중...
    (
        echo # Mock 모드로 실행 ^(실제 API 호출 안함^)
        echo MOCK_MODE=true
        echo ENVIRONMENT=development
        echo.
        echo # Threads API 설정 ^(실제 토큰으로 교체하세요^)
        echo THREADS_ACCESS_TOKEN=mock_token_for_testing
        echo THREADS_USER_ID=mock_user_id
        echo.
        echo # 데이터베이스
        echo DATABASE_PATH=./products.db
        echo.
        echo # 크롤링 URL
        echo CU_URL=https://cu.bgfretail.com/product/product.do?category=product^&depth2=6^&sf=N
    ) > .env
    echo ✅ Mock 모드 .env 파일 생성 완료
    echo.
)

echo.
echo ========================================
echo 선택하세요:
echo ========================================
echo 1. 크롤링 테스트
echo 2. 데이터베이스 테스트
echo 3. 전체 실행 (Mock 모드)
echo 4. FastAPI 서버 실행
echo 5. 종료
echo ========================================
echo.

set /p choice="선택 (1-5): "

if "%choice%"=="1" (
    echo.
    echo 🕷️  크롤링 테스트 실행 중...
    python scripts\test_crawl.py
) else if "%choice%"=="2" (
    echo.
    echo 💾 데이터베이스 테스트 실행 중...
    python scripts\test_db.py
) else if "%choice%"=="3" (
    echo.
    echo 🎯 전체 파이프라인 실행 중 (Mock 모드)...
    python scripts\daily_job.py
) else if "%choice%"=="4" (
    echo.
    echo 🌐 FastAPI 서버 시작 중...
    echo 📍 http://localhost:8000 에서 확인하세요
    python app\main.py
) else (
    echo 👋 종료합니다.
    exit /b
)

echo.
echo ========================================
echo ✅ 작업 완료!
echo ========================================
pause

