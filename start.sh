#!/bin/bash

# 색상 정의
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "========================================"
echo "🚀 CU 신상품 자동 게시 시스템 시작"
echo "========================================"
echo ""

# 가상환경 확인
if [ ! -d "venv" ]; then
    echo -e "${BLUE}📦 가상환경 생성 중...${NC}"
    python3 -m venv venv
fi

# 가상환경 활성화
echo -e "${BLUE}🔧 가상환경 활성화 중...${NC}"
source venv/bin/activate

# 패키지 설치
echo -e "${BLUE}📥 패키지 설치 중...${NC}"
pip install -q -r requirements.txt

# .env 파일 확인
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  .env 파일이 없습니다.${NC}"
    echo -e "${BLUE}📝 Mock 모드로 .env 파일 생성 중...${NC}"
    cat > .env << EOF
# Mock 모드로 실행 (실제 API 호출 안함)
MOCK_MODE=true
ENVIRONMENT=development

# Threads API 설정 (실제 토큰으로 교체하세요)
THREADS_ACCESS_TOKEN=mock_token_for_testing
THREADS_USER_ID=mock_user_id

# 데이터베이스
DATABASE_PATH=./products.db

# 크롤링 URL
CU_URL=https://cu.bgfretail.com/product/product.do?category=product&depth2=6&sf=N
EOF
    echo -e "${GREEN}✅ Mock 모드 .env 파일 생성 완료${NC}"
    echo ""
fi

echo ""
echo "========================================"
echo "선택하세요:"
echo "========================================"
echo "1. 크롤링 테스트"
echo "2. 데이터베이스 테스트"
echo "3. 전체 실행 (Mock 모드)"
echo "4. FastAPI 서버 실행"
echo "5. 종료"
echo "========================================"
echo ""

read -p "선택 (1-5): " choice

case $choice in
    1)
        echo ""
        echo -e "${BLUE}🕷️  크롤링 테스트 실행 중...${NC}"
        python scripts/test_crawl.py
        ;;
    2)
        echo ""
        echo -e "${BLUE}💾 데이터베이스 테스트 실행 중...${NC}"
        python scripts/test_db.py
        ;;
    3)
        echo ""
        echo -e "${BLUE}🎯 전체 파이프라인 실행 중 (Mock 모드)...${NC}"
        python scripts/daily_job.py
        ;;
    4)
        echo ""
        echo -e "${BLUE}🌐 FastAPI 서버 시작 중...${NC}"
        echo -e "${GREEN}📍 http://localhost:8000 에서 확인하세요${NC}"
        python app/main.py
        ;;
    *)
        echo -e "${YELLOW}👋 종료합니다.${NC}"
        exit 0
        ;;
esac

echo ""
echo "========================================"
echo -e "${GREEN}✅ 작업 완료!${NC}"
echo "========================================"

