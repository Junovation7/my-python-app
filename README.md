# My Python App

Flask 기반 웹 애플리케이션입니다.

## Cursor MCP - Google Drive 연동

이 프로젝트는 [Cursor](https://cursor.com)에서 Google Drive MCP 서버를 사용하도록 설정되어 있습니다.
MCP(Model Context Protocol)를 통해 Cursor AI가 Google Drive의 파일을 검색하고 읽을 수 있습니다.

### 기능

- **파일 검색**: Google Drive에서 쿼리로 파일 검색
- **파일 읽기**: Google Drive 파일 접근 및 자동 변환
  - Google Docs → Markdown
  - Google Sheets → CSV
  - Google Slides → 텍스트
  - Google Drawings → PNG
  - 기타 파일 → 원본 형식 유지

### 사전 준비: Google Cloud 프로젝트 설정

1. [Google Cloud Console](https://console.cloud.google.com/projectcreate)에서 새 프로젝트를 생성합니다.
2. [Google Drive API를 활성화](https://console.cloud.google.com/workspace-api/products)합니다.
3. [OAuth 동의 화면을 구성](https://console.cloud.google.com/apis/credentials/consent)합니다. (테스트용으로는 "내부"를 선택)
4. OAuth 범위에 `https://www.googleapis.com/auth/drive.readonly`를 추가합니다.
5. [OAuth 클라이언트 ID를 생성](https://console.cloud.google.com/apis/credentials/oauthclient)합니다. 애플리케이션 유형은 **"데스크톱 앱"** 을 선택합니다.
6. 클라이언트 OAuth 키의 JSON 파일을 다운로드합니다.
7. 다운로드한 파일 이름을 `gcp-oauth.keys.json`으로 변경하고 `~/.config/mcp/` 디렉토리에 저장합니다.

   ```bash
   mkdir -p ~/.config/mcp
   mv ~/Downloads/client_secret_*.json ~/.config/mcp/gcp-oauth.keys.json
   ```

### MCP 서버 설정

프로젝트 루트의 `.cursor/mcp.json` 파일에 Google Drive MCP 서버가 설정되어 있습니다:

```json
{
  "mcpServers": {
    "gdrive": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-gdrive"]
    }
  }
}
```

### 인증 (최초 1회)

MCP 서버를 처음 사용할 때 OAuth 인증이 필요합니다:

```bash
npx -y @modelcontextprotocol/server-gdrive auth
```

브라우저에서 Google 계정 인증 화면이 열리면 로그인하고 권한을 허용합니다.
인증 완료 후 `.gdrive-server-credentials.json` 파일이 생성됩니다.

### 사용 방법

1. 위의 사전 준비와 인증 과정을 완료합니다.
2. Cursor를 재시작합니다.
3. Cursor의 AI 채팅에서 Google Drive 파일을 검색하거나 읽을 수 있습니다.

**사용 예시:**
- "Google Drive에서 '프로젝트 기획서' 파일을 검색해줘"
- "Google Drive의 회의록 문서를 읽어줘"
- "내 Drive에서 최근 수정된 스프레드시트를 찾아줘"

### 주의사항

- `gcp-oauth.keys.json` 파일과 `.gdrive-server-credentials.json` 파일은 민감한 정보를 포함하므로 Git에 커밋하지 마세요.
- Node.js와 npm이 설치되어 있어야 합니다.
- 읽기 전용(`drive.readonly`) 권한만 사용하므로 파일 수정이나 삭제는 불가합니다.

## 로컬 실행

```bash
pip install -r requirements.txt
python main.py
```

서버가 `http://localhost:5000`에서 실행됩니다.
