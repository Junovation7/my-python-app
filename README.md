# My Python App

## Cursor MCP - Google Drive 설정

이 저장소에는 Cursor에서 Google Drive MCP 서버를 바로 사용할 수 있도록
`.cursor/mcp.json` 기본 설정이 포함되어 있습니다.

### 1) Google Cloud 준비

1. Google Cloud 프로젝트 생성
2. Google Drive API 활성화
3. OAuth 동의 화면 구성
4. OAuth scope에 `https://www.googleapis.com/auth/drive.readonly` 추가
5. OAuth Client ID를 **Desktop App** 유형으로 생성
6. 키 JSON 파일을 다운로드해서 프로젝트 루트에 `gcp-oauth.keys.json` 이름으로 저장

### 2) Cursor MCP 설정 파일

`.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "gdrive": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-gdrive"],
      "env": {
        "GDRIVE_OAUTH_PATH": "${workspaceFolder}/gcp-oauth.keys.json",
        "GDRIVE_CREDENTIALS_PATH": "${workspaceFolder}/.gdrive-server-credentials.json"
      }
    }
  }
}
```

### 3) 첫 인증(auth)

초기 1회 인증이 필요합니다. 터미널에서 다음 명령을 실행한 뒤, 브라우저 인증을 완료하세요.

```bash
npx -y @modelcontextprotocol/server-gdrive auth
```

인증이 끝나면 `.gdrive-server-credentials.json` 파일이 생성됩니다.
이 파일과 OAuth 키 파일은 민감정보이므로 Git에 커밋하지 마세요.

