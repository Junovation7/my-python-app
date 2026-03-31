# My Python App

Flask 기반의 Python 웹 애플리케이션입니다.

## 실행 방법

### 로컬 실행

```bash
pip install -r requirements.txt
python main.py
```

### Docker 실행 (권장)

```bash
# Docker Compose 사용
docker compose up -d

# 또는 직접 빌드 및 실행
docker build -t my-python-app .
docker run -d -p 5000:5000 my-python-app
```

접속: http://localhost:5000

## Docker 설치 가이드

Docker 설치 및 상세 실행 방법은 [Docker 설치 가이드](docs/docker-installation-guide.md)를 참고하세요.

## API 엔드포인트

| 경로 | 설명 |
|------|------|
| `/` | 메인 페이지 |
| `/test` | 테스트 페이지 |

## 환경 변수

| 변수명 | 설명 | 기본값 |
|--------|------|--------|
| `PORT` | 서버 포트 | `5000` |
