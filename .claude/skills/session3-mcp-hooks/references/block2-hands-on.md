# Block 2: MCP + Hooks 실습

## EXPLAIN

> 🎙️ **설명 대본 (이대로 말하듯, ≤6줄 — 낭독 금지, 요약만)**
> - 도구 하나를 연결하고 Hook 하나를 건다. 둘 다 Claude에게 시킨다.
> - MCP 순서: 도구 선택 → 연결 → `/mcp`로 확인 → 간단한 요청으로 테스트.
> - Hook 순서: 요청 → settings.json에 추가됨 → 테스트 파일로 확인.
> - 명령 Hook의 출력은 화면에 안 보인다. `change-log.txt` 파일로 확인한다.
> - 안 되면 Claude에게 설정 파일을 보고 원인을 찾게 한다.

### MCP 연결 순서

1. **도구 선택** — 가장 자주 쓰는 것부터 (Notion 추천)
2. **연결 명령어 실행** — `claude mcp add --transport http [이름] [URL]`
3. **확인** — `/mcp`로 연결 상태 확인
4. **테스트** — 간단한 요청으로 작동 확인

### 주요 MCP 서버 연결 명령어

| 서버 | 방법 | 명령어/절차 |
|------|------|------------|
| **Notion** | CLI | `claude mcp add --transport http notion https://mcp.notion.com/mcp` |
| **Slack** | Connectors | 아래 절차 참고 |
| **Gmail** | Connectors | Slack과 동일한 절차 (Gmail 선택) |

**Slack/Gmail 연결 절차 (Connectors 방식):**

1. [claude.ai/customize/connectors](https://claude.ai/customize/connectors) 접속 (메뉴: **Customize → Connectors**)
2. **Discover**에서 원하는 서비스(Slack, Gmail 등) 검색
3. **Connect to Claude** 클릭
4. OAuth 인증 화면에서 **Allow** → 연결 완료
5. Claude Code(터미널/IDE)에서 `/mcp`로 연결 상태 확인

> **참고:** Connectors로 연결한 서버는 claude.ai 계정에 연동된다. Claude Code에 claude.ai 구독 계정으로 로그인한 경우에만 터미널과 IDE에서 자동으로 보인다(API 키 로그인에서는 안 보인다). Team·Enterprise는 관리자가 먼저 추가해야 한다.

### Hook 설정 순서

1. Claude에게 Hook 설정 요청
2. settings.json에 자동 추가됨
3. 테스트로 동작 확인

### 자주 발생하는 문제와 해결법

| 증상 | 원인 | 해결 |
| ---- | ---- | ---- |
| `/mcp`에 서버가 안 보임 | CLI 명령어 오타 또는 URL 오류 | `claude mcp list`로 등록 상태 확인. 안 되면 삭제 후 재등록 |
| MCP 연결은 됐는데 요청이 실패 | OAuth 인증 만료 또는 권한 부족 | claude.ai Customize → Connectors에서 Disconnect → 재연결 |
| Hook이 실행되지 않음 | matcher 값이 실제 도구명과 불일치 | `Write`, `Edit`, `Read` 등 정확한 도구명 사용. 대소문자 구분 |
| Hook 실행 시 에러 발생 | 쉘 스크립트 구문 오류 | 터미널에서 command 부분만 직접 실행하여 오류 확인 |

> 📎 **더 보기** (`references/more.md`, 물으면 펼친다): 오늘 할 것 · 디버깅 3단계

---

## EXECUTE

다음을 직접 실행해보세요:

**Step 1: MCP 서버 연결**
- 아래 중 하나를 선택해서 실행:

옵션 A (Notion — CLI):
```
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

옵션 B (Slack/Gmail — Connectors):
```
claude.ai → Customize → Connectors → 원하는 서비스에서 Connect to Claude 클릭
```

옵션 C (다른 서버):
```
내가 자주 쓰는 도구를 MCP로 연결하고 싶어. 추천해줘.
```

**Step 2: 연결 확인 및 테스트**
```
/mcp
```
연결된 서버가 보이면, 간단한 테스트 요청:
```
Notion에서 최근 수정한 페이지 3개를 보여줘
```

**Step 3: Claude에게 Hook 설정 시키기**

```text
파일을 생성할 때마다 ./change-log.txt에 현재 시간을 한 줄 추가하는 Hook을 설정해줘.
설정 완료 후, 제대로 작동하는지 테스트 파일을 하나 만들어서 change-log.txt를 확인해줘.
```

- Claude가 settings.json에 Hook을 추가하고, 테스트까지 해줌
- **핵심: Hook의 JSON 문법을 직접 쓸 필요 없다. Claude에게 "이런 자동화를 걸어줘"라고 말하면 된다**
- 결과가 기대와 다르면: "matcher를 Write 대신 Edit으로 바꿔줘" 등 수정 지시

> ✅ **이렇게 되면 성공:** ① `/mcp`에 방금 추가한 서버가 목록에 보이고, ② 테스트 파일을 만들었을 때 `./change-log.txt`에 시간 한 줄이 자동으로 추가되면 성공. (명령 Hook의 출력은 화면에 보이지 않으니, 파일로 확인한다.)

**막힐 때:**
- `/mcp`에 서버가 안 보이면 `claude mcp list`로 등록 상태를 본다. 안 되면 삭제 후 다시 등록한다.
- Hook이 안 돌면 matcher가 `Write`·`Edit`처럼 정확한 도구명인지(대소문자 구분) 확인한다.
- 회사 규정으로 외부 연결이 안 되면 Step 1~2는 건너뛰고 Step 3만 한다. 이 경우 `change-log.txt`에 한 줄이 생기면 완료다.
- 그 밖의 증상은 위 "자주 발생하는 문제와 해결법" 표를 본다.

---
위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.

---

## QUIZ

**문제:** Notion에서 데이터를 가져와 파일로 저장할 때, 자동 백업도 하고 싶다면?

| 선택지 | 내용 |
|--------|------|
| A | MCP로 Notion을 연결하고, Hook으로 파일 저장 시 자동 백업 |
| B | Hook으로 Notion을 연결하고, MCP로 백업 설정 |
| C | MCP 서버 설정에서 자동 백업 옵션을 활성화 |

**정답:** A — MCP는 외부 도구 연결(Notion 접근), Hook은 작업 전후 자동 실행(파일 저장 시 백업). 역할이 분리되어 있다. "어디에 접근할 것인가"는 MCP, "자동으로 뭘 할 것인가"는 Hook이다.
- B 오답: 역할이 뒤바뀌었다 — Hook은 연결 도구가 아니고, MCP는 백업 자동화 도구가 아니다.
- C 오답: MCP 서버 설정에 "자동 백업 옵션" 같은 건 없다 — 백업 자동화는 Hook의 몫이다.

**적용 문제 (시나리오):** `claude mcp add`로 Notion을 추가했는데 `/mcp` 목록에 안 보인다.

| 선택지 | 내용 |
|--------|------|
| A | 일단 Notion에 데이터를 요청해 보고 응답이 오는지로 판단한다 |
| B | "방금 추가한 MCP 서버가 안 보여. `claude mcp list`로 등록 상태를 확인하고 문제를 찾아줘"라고 Claude에게 시킨다 |
| C | settings.json을 직접 열어 한 줄씩 손으로 고친다 |

**정답:** B — 목록에 안 보일 때는 명령어 오타·URL 오류가 흔하다. 등록 상태부터 확인하고, 디버깅도 Claude에게 맡기는 것이 빠르다.
- A 오답: 목록에 없는 서버에 요청하면 실패만 반복된다 — 등록 여부부터 확인해야 한다.
- C 오답: JSON을 직접 손볼 필요가 없다 — Claude에게 확인·수정을 시키면 된다.
