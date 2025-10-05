# Binance Futures GPT Autotrade (Python)

이 프로젝트는 Binance Futures(선물)에서 **SMA 교차 신호**를 기반으로
**리스크 관리(손절/익절, 포지션 사이징)** 를 적용해 자동주문을 수행합니다.
처음에는 **Testnet**에서 충분히 검증한 뒤 실전에 적용하세요.

## 주요 기능
- 선물 캔들 데이터 수집 (python-binance)
- SMA(단기/장기) 교차 신호 생성
- 리스크 관리(손절·익절·포지션 크기 자동 산출)
- 시장가 주문 실행 + 예외 처리
- 디스코드 웹훅 알림
- 백테스트 및 페이퍼 트레이딩
- Docker 컨테이너 실행 지원

## 빠른 시작
1. 레포 클론
2. `cp .env.example .env` 후 환경변수 채우기 (키는 절대 커밋 금지)
3. `pip install -r requirements.txt`
4. 테스트넷 권장: `.env`의 `BINANCE_TESTNET=true`
5. 백테스트: `python src/backtest.py`
6. 페이퍼: `python src/paper.py`
7. 실거래 봇(테스트넷): `python src/bot.py`

## 주의
- API 키에 **출금 권한을 절대 부여하지 마세요**.
- **테스트넷**에서 최소 1~2주 운용 후 실전에 전환하세요.
- 본 프로젝트는 교육용 샘플입니다. 손익은 전적으로 본인 책임입니다.
