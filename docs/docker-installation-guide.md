# Docker 설치 및 실행 가이드

이 문서는 Docker를 이용하여 My Python App을 설치하고 실행하는 방법을 안내합니다.

---

## 1. 사전 준비

### Docker 설치

운영체제에 맞는 Docker를 설치합니다.

#### macOS

1. [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/) 다운로드
2. `.dmg` 파일 실행 후 Applications 폴더로 드래그
3. Docker Desktop 실행 후 상단 메뉴바에서 Docker 아이콘 확인
4. 터미널에서 설치 확인:
   ```bash
   docker --version
   docker compose version
   ```

> **참고**: Docker Desktop은 유료 라이선스가 필요할 수 있습니다. 사내에서 사용 시 무형자산 신청서를 통해 라이선스를 신청하세요.

#### Windows

1. [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/) 다운로드
2. 설치 프로그램 실행 (WSL 2 백엔드 권장)
3. 설치 완료 후 재부팅
4. PowerShell에서 설치 확인:
   ```powershell
   docker --version
   docker compose version
   ```

#### Linux (Ubuntu/Debian)

```bash
# Docker 공식 GPG 키 추가
sudo apt-get update
sudo apt-get install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Docker 저장소 추가
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Docker 설치
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 현재 사용자를 docker 그룹에 추가 (sudo 없이 사용하기 위함)
sudo usermod -aG docker $USER
newgrp docker

# 설치 확인
docker --version
docker compose version
```

---

## 2. 프로젝트 클론

```bash
git clone <repository-url>
cd my-python-app
```

---

## 3. Docker로 실행하기

### 방법 1: Docker Compose 사용 (권장)

가장 간단한 방법입니다.

```bash
# 빌드 및 실행
docker compose up -d

# 로그 확인
docker compose logs -f

# 중지
docker compose down
```

### 방법 2: Docker 명령어 직접 사용

```bash
# 이미지 빌드
docker build -t my-python-app .

# 컨테이너 실행
docker run -d -p 5000:5000 --name my-python-app my-python-app

# 로그 확인
docker logs -f my-python-app

# 컨테이너 중지 및 삭제
docker stop my-python-app
docker rm my-python-app
```

---

## 4. 접속 확인

실행 후 브라우저에서 아래 주소로 접속합니다:

- 메인 페이지: http://localhost:5000
- 테스트 페이지: http://localhost:5000/test

---

## 5. 환경 변수 설정

| 변수명 | 설명 | 기본값 |
|--------|------|--------|
| `PORT` | 애플리케이션 포트 | `5000` |

Docker Compose에서 환경 변수를 변경하려면 `docker-compose.yml`의 `environment` 섹션을 수정합니다:

```yaml
services:
  web:
    build: .
    ports:
      - "8080:8080"
    environment:
      - PORT=8080
```

---

## 6. 개발 환경에서 사용하기

소스 코드 변경 시 자동으로 반영되도록 볼륨 마운트를 사용할 수 있습니다:

```bash
docker run -d -p 5000:5000 -v $(pwd):/app --name my-python-app-dev my-python-app
```

---

## 7. 사내 Harbor 레지스트리 사용

사내 컨테이너 레지스트리(Harbor)를 사용하는 경우:

```bash
# Harbor 로그인
docker login wcr.baemin.in

# 이미지 태깅
docker tag my-python-app wcr.baemin.in/<project>/my-python-app:<tag>

# 이미지 푸시
docker push wcr.baemin.in/<project>/my-python-app:<tag>
```

> Harbor 가이드: https://cloud.wiki.woowa.in/wiki/spaces/TECHSTANDARD/pages/112780231/02.+Harbor

---

## 8. 트러블슈팅

### Docker 데몬이 실행되지 않는 경우

```
Cannot connect to the Docker daemon. Is the docker daemon running?
```

- **macOS/Windows**: Docker Desktop이 실행 중인지 확인
- **Linux**: `sudo systemctl start docker`

### 포트 충돌

```
Bind for 0.0.0.0:5000 failed: port is already allocated
```

다른 포트를 사용합니다:
```bash
docker run -d -p 8080:5000 my-python-app
```

### 이미지 빌드 실패

캐시를 무시하고 다시 빌드합니다:
```bash
docker build --no-cache -t my-python-app .
```

---

## 참고 문서

- [Docker 공식 문서](https://docs.docker.com/)
- [Docker Compose 공식 문서](https://docs.docker.com/compose/)
- 사내 기술 표준 위키: https://cloud.wiki.woowa.in/wiki/spaces/TECHSTANDARD
