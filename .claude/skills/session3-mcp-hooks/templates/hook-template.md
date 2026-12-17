# Hook 설정 템플릿

아래 템플릿을 참고하여 개인용 `.claude/settings.local.json`에 Hook을 추가하고, 검증한 뒤 팀 공유용 `settings.json`으로 옮기세요. 기존 설정은 지우지 말고 `hooks` 항목만 합칩니다.
`{...}` 부분을 자신의 업무에 맞게 채우면 됩니다.

---

## 템플릿

```json
{
  "hooks": {
    "{실행 시점}": [
      {
        "matcher": "{대상 도구}",
        "hooks": [
          {
            "type": "command",
            "command": "{실행할 쉘 명령어}"
          }
        ]
      }
    ]
  }
}
```

---

## 작성 가이드

### 1. 실행 시점 (4가지)

| 시점 | 언제 실행 | 기획자 활용 예시 |
|------|-----------|-----------------|
| `PreToolUse` | 도구 실행 **직전** | 중요 파일 삭제 차단, 경고 알림 |
| `PostToolUse` | 도구 실행 **직후** | 산출물 백업, 포맷 검증 |
| `PreCompact` | 컨텍스트 압축 **직전** | 핵심 맥락 보존 메모 |
| `Stop` | Claude가 응답을 마쳤을 때 | 작업 로그 기록, 알림 전송 |

### 2. matcher (대상 도구)

| matcher 값 | 의미 |
|------------|------|
| `Write` | 파일 생성 시 |
| `Edit` | 파일 수정 시 |
| `Read` | 파일 읽기 시 |
| `Bash` | 터미널 명령 실행 시 |

### 3. command (쉘 명령어)

> **참고:** Hook은 도구 실행 정보를 **stdin의 JSON 데이터**로 전달받는다. 복잡한 파싱이 필요한 경우 `jq` 등을 사용할 수 있지만, 대부분의 경우 **Claude에게 "이런 자동화 Hook 설정해줘"라고 요청하면 알아서 작성해준다.** JSON 문법을 직접 쓸 필요 없다.

---

## 기획자용 Hook 예시

> **핵심:** 아래 예시는 참고용이다. 실제로는 Claude에게 원하는 자동화를 자연어로 설명하면 설정 파일에 추가해준다.

### 파일 생성 기록

파일을 만들 때마다 프로젝트 폴더의 `change-log.txt`에 시간 한 줄 추가 (명령 Hook의 `echo` 출력은 화면에 보이지 않는다. 화면에 띄우려면 JSON `systemMessage`를 반환해야 한다):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          {
            "type": "command",
            "command": "date >> \"$CLAUDE_PROJECT_DIR/change-log.txt\""
          }
        ]
      }
    ]
  }
}
```

Git Bash가 없는 Windows에서는 안쪽 `hooks` 항목을 이렇게 쓴다:

```json
{
  "type": "command",
  "shell": "powershell",
  "command": "Get-Date -Format o | Add-Content -LiteralPath (Join-Path $env:CLAUDE_PROJECT_DIR 'change-log.txt')"
}
```

### 산출물 자동 백업

파일을 쓸 때마다 `backups/` 안에 새 폴더를 만들어 원래 이름 그대로 복사한다. 같은 초에 두 파일을 써도 서로 덮어쓰지 않는다. (`jq`가 설치된 macOS·Linux·Git Bash용):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          {
            "type": "command",
            "command": "f=$(jq -er '.tool_input.file_path') && mkdir -p \"$CLAUDE_PROJECT_DIR/backups\" && d=$(mktemp -d \"$CLAUDE_PROJECT_DIR/backups/$(date +%Y%m%d_%H%M%S).XXXXXX\") && cp \"$f\" \"$d/\""
          }
        ]
      }
    ]
  }
}
```

### 파일 수정 로깅

파일이 수정될 때마다 로그 기록:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "echo \"[$(date '+%H:%M:%S')] 파일 변경됨\" >> \"$CLAUDE_PROJECT_DIR/change-log.txt\""
          }
        ]
      }
    ]
  }
}
```
