# Claude Workshop Lv.2 — 비개발자를 위한 Claude Code 확장

> **대상:** Claude Code를 처음 확장하는 비개발자 (기획자, UX 리서처, PM 등)
> **전제:** Claude Code 설치 완료 + 기본 대화 경험 (프롬프트 입력 → 결과 확인 수준)
> **총 소요:** 필수 약 81분(S1·S2) + 선택 약 90분(S3·S4·워크숍). 설계할 때 잡은 예상 시간이다
> **핵심 메타포:** Claude Code = "나만의 팀을 조직하는 것"
> **시리즈 위치:** [로드맵](https://github.com/hello-dongil-kim/claude-workshop) · Lv.1(앱 기초) → **Lv.2(Claude Code 확장) ← 이 워크샵** → Lv.3(업무 자동화) → Lv.4(팀으로 넘기기) · 선택 분기: Obsidian(두 번째 뇌 I) → Knowledge(두 번째 뇌 II)

---

## 핵심 요약 — 꼭 해야 할 것 vs 하지 말아야 할 것

| 구분 | 항목 | 이유 |
| ---- | ---- | ---- |
| ✅ DO | **폴더 단위로 작업 시작** | Claude Code는 폴더 전체를 보고 작업. 파일 하나만 올리면 맥락을 놓침 |
| ✅ DO | **`/init`으로 CLAUDE.md 생성 후 직접 다듬기** | 매 세션 자동 로드되는 '작업 매뉴얼'. 한 번 써두면 반복 설명 불필요 |
| ✅ DO | **CLAUDE.md는 200줄 이내로 유지** | 길수록 Claude가 지침을 놓치기 쉽다 |
| ✅ DO | **작업이 바뀔 때마다 `/clear`** | 이전 작업 내용이 쌓이면 성능이 떨어짐 |
| ✅ DO | **복잡한 작업은 Plan Mode로 먼저 탐색** | 파일을 고치기 전에 계획부터 본다. 잘못된 방향 실행 예방 |
| ✅ DO | **프롬프트에 형식·분량·저장 위치를 구체적으로 지정** | "잘 정리해줘"는 결과가 매번 다름 |
| ✅ DO | **탐색·조사는 서브에이전트에 위임** | 탐색 과정이 메인 대화를 오염시키지 않음 |
| ✅ DO | **반복 작업은 Skills로 자동화** | 한 번 만들어두면 이후 한 줄로 실행 |
| ✅ DO | **결과물은 기대치와 비교 검증** | AI는 그럴듯한 환각을 만들 수 있음 |
| ❌ DON'T | **한 세션에 관련 없는 여러 작업 섞기** | 이전 작업 잔여물이 현재 작업에 영향 |
| ❌ DON'T | **같은 문제를 2회 이상 같은 대화에서 고치기** | `/clear` 후 재시작이 빠름 |
| ❌ DON'T | **CLAUDE.md를 한 번 쓰고 방치** | 현재 상황과 어긋나면 잘못된 방향으로 유도 |
| ❌ DON'T | **범위 없이 "다 찾아봐" 식 요청** | 무한 탐색으로 컨텍스트·비용 낭비 |
| ❌ DON'T | **Plan Mode 건너뛰고 바로 실행** | 복잡한 작업일수록 잘못된 수정 위험 |
| ❌ DON'T | **결과물을 검증 없이 수락** | 환각·오탈자·잘못된 수치가 그대로 최종본에 남음 |
| ❌ DON'T | **Bypass permissions를 기본 모드로 사용** | 모든 작업 자동 승인 → 되돌리기 어려운 변경 발생 |

---

## 이 과정을 마치면

- CLAUDE.md로 프로젝트 맥락을 설계할 수 있다
- Skills로 전문 지식을 자동 로딩할 수 있다
- (선택) MCP로 외부 도구(Notion, Slack, Gmail 등)를 연결할 수 있다
- (선택) Subagent로 보조 작업을 위임할 수 있다
- (선택) 이 모든 것을 Plugin으로 팀에 배포할 수 있다

> **사내 도구 연동:** 회사에서 Confluence·Jira 같은 사내 도구를 쓴다면, Lv.2 완료 후 회사 내부의 사내 연동 가이드를 따라 Claude Code에 연결할 수 있습니다. Session 3(MCP)에서 배우는 개념이 그대로 적용됩니다.

## 기대 효과

### 세션별 역량 변화

| 세션 | Before | After |
| ---- | ------ | ----- |
| **S1** | 매 세션마다 같은 설명 반복, 작업 방식 비효율 | 프로젝트 규칙 자동 적용 + 4단계 워크플로우로 체계적 작업 |
| **S2** | 도메인 전문 지식을 매번 프롬프트에 입력 | 맥락이 맞으면 전문 지식이 자동 로딩 |
| **S3** | Notion/Slack 내용을 수동 복붙 | Claude가 외부 도구에 직접 접근 + 품질 체크 자동화 |
| **S4** | 리서치·분석을 혼자 순차적으로 처리 | 전문 에이전트에게 위임하여 병렬 처리 |
| **WS** | 워크플로우를 팀원마다 개별 세팅 | 한 번 패키징하면 팀원이 같은 묶음을 설치 |

### 핵심 산출물

필수 구간을 마치면 1~2번, 선택 구간까지 하면 3~5번이 남습니다:

1. **나만의 CLAUDE.md** — 프로젝트 규칙서 (언어, 포맷, 톤, 산출물 구조)
2. **Skill 파일 1~2개** — 자주 하는 업무의 전문 지식 자동 로딩
3. **MCP 서버 1개 연결** — Notion/Slack/Gmail 등 실제 도구 연동
4. **Hook 설정 1개** — 산출물 자동 백업, 포맷 검증 등
5. **Subagent 설계 1개** — 리서치/분석 등 보조 작업 위임 구조

### 비개발자에게 특히 유용한 이유

이 과정은 코딩 부트캠프가 아닙니다. **여러분이 이미 잘 하는 "문서로 설계하기"가 그대로 Claude Code 확장 역량이 되는 과정**입니다.

| 여러분의 기존 역량 | Claude Code에서의 활용 |
| ----------------- | --------------------- |
| 프로세스 문서 작성 | CLAUDE.md — 한 번 쓰면 항상 적용 |
| 템플릿 설계 | SKILL.md — 맥락에 맞게 자동 로딩 |
| 체크리스트 만들기 | Hooks — 자동 실행 품질 체크 |
| 팀원에게 업무 위임 | Subagents — 구조적 작업 위임 |
| 팀 표준 배포 | Plugins — 원클릭 설치 패키지 |

모든 확장 기능은 **마크다운 문서와 JSON 설정 파일**로 구성됩니다. 코딩 경험이 없어도 즉시 시작할 수 있습니다.

---

## 환경 전환 안내

> **Lv.1에서 오셨나요?** Lv.1은 Claude 앱(웹/데스크톱)에 파일을 첨부하여 진행했습니다. **Lv.2부터는 Claude Code 안에서 진행합니다.** 환경이 완전히 바뀌므로 아래 사항을 확인하세요:
>
> | 항목 | Lv.1 | Lv.2 |
> | ---- | ---- | ---- |
> | 실행 환경 | Claude 앱 (웹/데스크톱) | Claude Code (IDE / 터미널 / 데스크톱 앱 Code 탭) |
> | 튜터 구동 | 파일 첨부 → "실행해줘" | 폴더 열기 → Claude Code 패널/터미널에서 `/session1-claude-md` 입력 |
> | 파일 생성 | 대화창의 답을 직접 저장 (Part 11에서 처음으로 폴더에 파일 생성) | 내 폴더에 실제 파일 생성 |
> | 진행 방식 | 2Phase (설명·실습 → 결과 확인 → 퀴즈) | 2Phase + 퀴즈 전 산출물 확인 + `progress.md`에 진도 저장 |

## 사전 준비

| 항목 | 요구사항 |
| ---- | -------- |
| Claude Code | 설치 완료 (IDE 확장, 데스크톱 앱, CLI 중 하나). S3·WS의 터미널 명령은 CLI가 필요하다 — 터미널에서 `claude --version`으로 확인 |
| 계정 | Claude Pro, Max, Ultra, Team, Enterprise 중 하나 (또는 Claude Console 계정) |
| OS | macOS 13.0+ / Windows 10 (1809)+ |
| IDE | VS Code (권장), Cursor. 그 밖의 VS Code 기반 IDE는 Open VSX에서 설치. 또는 데스크톱 앱 |
| 인터넷 | 필요 |

---

## 사용 환경

IDE, 터미널, 또는 데스크톱 앱 중 편한 환경에서 진행합니다. 세 환경 모두 **내 컴퓨터의 폴더를 열어** 진행합니다. 웹 앱(claude.ai/code)은 클라우드에서 도는 세션이라 이 실습(로컬 파일, Hook, 플러그인)에는 쓰지 않습니다.

### A. IDE (VS Code 권장)

| 단계 | 방법 |
| ---- | ---- |
| **시작** | IDE에서 claude-workshop-lv2 폴더 열기 (File → Open Folder) → Claude Code 패널 자동 활성화 |
| **대화** | Claude Code 패널의 입력창에 메시지 또는 `/` 명령어 입력 |
| **새 세션** | 명령 팔레트(`Cmd/Ctrl+Shift+P`)에서 'Claude Code: Open in New Tab' 실행. 입력창에 `/clear`를 쳐도 새 대화가 된다 |
| **파일 확인** | 에디터에서 바로 열림 — 변경사항을 실시간으로 볼 수 있어 편리 |
| **터미널 명령** | IDE 내장 터미널 사용 (예: `claude mcp add ...`) |

### B. 터미널 (CLI)

| 단계 | 방법 |
| ---- | ---- |
| **시작** | `cd "[claude-workshop-lv2 경로]"` → `claude` (경로에 공백이 있으면 따옴표 필요. macOS·Windows PowerShell 공통) |
| **대화** | 터미널에서 직접 메시지 또는 `/` 명령어 입력 |
| **새 세션** | `/exit`으로 종료 → `claude`로 재시작, 또는 새 터미널 탭 |
| **파일 확인** | `cat`, `open` 명령어 또는 별도 에디터에서 확인 |
| **터미널 명령** | 현재 터미널에서 바로 실행 |

### C. 데스크톱 앱

이 워크숍은 **Code 탭**에서 로컬 폴더를 열어 진행합니다. (화면 배치와 이름은 버전에 따라 다를 수 있습니다.)

| 탭 | 용도 | 워크숍 진행 |
| --- | --- | --- |
| **Chat** | 파일 없이 일반 대화 | — |
| **Code** | 폴더를 열고 파일 직접 읽기/수정 | **이 탭에서 진행** |
| **Cowork** | 맡겨 두는 긴 작업 | Session 4에서 다룸 |

---

## 시작하기

환경을 열고, Claude Code에서 아래를 입력합니다:

```text
/session1-claude-md
```

또는 자연어로:

```text
세션 1 시작해줘
```

---

## 커리큘럼

```text
Session 1  →  Session 2  →  Session 3  →  Session 4  →  Workshop
 CLAUDE.md      Skills      MCP & Hooks     Agents       Plugins
  ★☆☆☆☆       ★★★☆☆       ★★★★☆        ★★★★★        실습
  ~46분         ~35분         ~30분          ~35분         ~25분
```

| 세션 | 주제 | 블록 | 산출물 | 시작 명령 |
| ---- | ---- | ---- | ------ | --------- |
| **S1** | CLAUDE.md — 프로젝트 브리핑 + 핵심 워크플로우 | 4 | 나만의 CLAUDE.md | `/session1-claude-md` |
| **S2** | Skills — 자동 로딩 전문 지식 | 3 | Skill 파일 1개 | `/session2-skills` |
| **S3** | MCP & Hooks — 도구·자동화 | 3 | MCP 연결 + Hook 설정 | `/session3-mcp-hooks` |
| **S4** | Agents — 작업 위임 | 3 | Subagent 설계 | `/session4-agents` |
| **WS** | Plugins — 팀에 배포하기 | 2 | 나만의 Skill 완성 | `/workshop-plugins` |

### 필수 구간과 선택 구간

| 구간 | 세션 | 누구에게 |
| ---- | ---- | -------- |
| **필수** (~81분) | S1 CLAUDE.md, S2 Skills | 모두. 비개발 실무자 과정은 여기까지 하면 다음 편으로 갈 수 있다 |
| **선택** (~90분) | S3 MCP & Hooks, S4 Agents, WS Plugins | 외부 도구 연결·위임·배포까지 직접 해 보고 싶은 사람. 회사 규정상 외부 연결·플러그인 설치가 막혀 있으면 각 블록 `막힐 때`의 대체 완료 조건을 따른다(S3는 Hook만, WS는 Skill 만들기까지) |

### 마친 뒤 — 다음 편

필수 구간을 마치면 **CLAUDE.md와 Skill 1개**가 남는다. 이 둘을 들고 [Lv.3 — 업무 자동화](https://github.com/hello-dongil-kim/claude-workshop-automation)로 간다. 반복 업무 하나를 문제 정의부터 예약 실행·운영까지 한 바퀴 돈다. 전체 순서와 진단은 [로드맵](https://github.com/hello-dongil-kim/claude-workshop)에 있다.

---

## 진행 방법

### 1. 블록 선택

세션을 시작하면 블록 목록이 표시됩니다. 처음이면 Block 0부터 순서대로 진행하세요.

### 2. 2-Phase 진행

각 블록은 **두 단계**로 진행됩니다:

| Phase | 내용 | 사용자 액션 |
| ----- | ---- | ---------- |
| **A** | 개념 설명 + 실습 안내 | 직접 실행해보기 |
| **B** | 산출물 확인 → 퀴즈 | 정답 선택 → 피드백 → 다음 블록 |

실행이 끝나면 "완료" 또는 "다음"이라고 입력하세요. 튜터는 퀴즈 전에 그 블록에서 만들기로 한 것이 실제로 있는지 먼저 봅니다. 없으면 퀴즈를 미루고 해당 Step으로 돌려보냅니다.

### 3. 세션 간 이동

순서대로 진행을 추천합니다. 이미 아는 블록은 "이 블록 알아요"라고 말하면 1분 요약 뒤 퀴즈로 갑니다. 다만 CLAUDE.md(S1 Block 1)와 Skill(S2 Block 2)은 다음 편에서 쓰므로 만들어 두어야 합니다.

---

## 전체 확장 기능 계층 구조

```text
Plugins (배포·패키징)
  └ Agent Teams (병렬 협업)
    └ Subagents (독립 위임)
      └ Hooks (자동화) + MCP (도구 연결)
        └ Skills (자동 로딩 지식)
          └ CLAUDE.md (기본)
```

---

## 파일 구조

```text
claude-workshop-lv2/
├── README.md
├── progress.md                    학습 진도 (튜터가 갱신)
└── .claude/skills/
    ├── session1-claude-md/        ★☆☆☆☆  ~46분
    │   ├── SKILL.md
    │   ├── references/ (블록 4 + more.md)
    │   └── templates/ (1)
    ├── session2-skills/           ★★★☆☆  ~35분
    │   ├── SKILL.md
    │   ├── references/ (블록 3 + more.md)
    │   └── templates/ (1)
    ├── session3-mcp-hooks/        ★★★★☆  ~30분
    │   ├── SKILL.md
    │   ├── references/ (블록 3 + more.md)
    │   └── templates/ (1)
    ├── session4-agents/           ★★★★★  ~35분
    │   ├── SKILL.md
    │   ├── references/ (블록 3 + more.md)
    │   └── templates/ (1)
    └── workshop-plugins/          실습    ~25분
        ├── SKILL.md
        ├── references/ (블록 2 + more.md)
        └── templates/ (1)

scripts/check_blocks.py            블록 구조 검사 (만드는 사람용)
```

---

## 학습 진도 추적

각 세션을 시작하면 블록 목록이 표시됩니다. 진도는 레포에 든 `progress.md`에 저장됩니다. 내용은 아래와 같습니다:

```text
[ ] S1 Block 0: CLAUDE.md 개념 + 권한 모드 + 컨텍스트 관리
[ ] S1 Block 1: CLAUDE.md 실습 + 4단계 워크플로우
[ ] S1 Block 2: 프롬프트 패턴 + 메모리 + 비용 관리 + 팀 공유
[ ] S1 Block 3: 프로젝트 구조 전체 맵
[ ] S2 Block 0: Skills 개념 (vs CLAUDE.md)
[ ] S2 Block 1: SKILL.md 구조 (description 설계)
[ ] S2 Block 2: 나만의 첫 Skill 만들기
[ ] S3 Block 0: MCP 개념 + 연결
[ ] S3 Block 1: Hooks 개념 + 4가지 시점
[ ] S3 Block 2: MCP + Hook 실습
[ ] S4 Block 0: Subagent 개념 + Cowork에 긴 작업 맡기기
[ ] S4 Block 1: Subagent 설계
[ ] S4 Block 2: Agent Teams + 서브에이전트 병렬 실행
[ ] WS Block 0: Plugin 개념 + 탐색
[ ] WS Block 1: 플러그인 체험 + 나만의 Skill
```

> **팁:** 각 세션을 다시 시작하면 튜터가 `progress.md`를 읽고 완료한 블록을 확인한 뒤 "이어서 진행할까요?"라고 제안하며, 블록을 마칠 때마다 해당 줄을 자동으로 `[x]`로 갱신합니다. 이미 아는 블록은 "이 블록 알아요"라고 말하면 1분 요약 뒤 '퀴즈'라고 입력하면 실습 확인 없이 퀴즈를 냅니다. 이때 실습 산출물이 없으면 `[x]` 대신 `퀴즈만`이라고 남습니다. 평소처럼 '완료'라고 하면 산출물을 먼저 확인합니다.

---

## 빠른 시작 체크리스트

Claude Code를 처음 시작하는 분을 위한 순서:

- [ ] **1단계**: Claude Code 환경 준비 (IDE 확장, 데스크톱 앱, CLI 중 하나)
- [ ] **2단계**: claude-workshop-lv2 폴더 열기 (IDE: File → Open Folder / 터미널: `cd` → `claude`)
- [ ] **3단계**: `/session1-claude-md` 입력 — `/init`으로 CLAUDE.md를 만드는 일은 S1 Block 1에서 안내한다
- [ ] **4단계**: CLAUDE.md에 본인의 역할, 선호 형식, 작업 맥락 추가 (S1 Block 1)
- [ ] **5단계**: Plan mode로 전환 후 첫 작업 탐색
- [ ] **6단계**: Manual 모드로 전환 후 간단한 작업 실행
- [ ] **7단계**: 사내 도구(위키·이슈 트래커 등) 연동 (Session 3에서 상세히 다룸)
- [ ] **8단계**: 반복 작업이 생기면 Skills로 자동화 (Session 2에서 상세히 다룸)
- [ ] **9단계**: 작업 위임이 필요하면 Subagent / 서브에이전트 병렬 실행 / Cowork 활용 (Session 4에서 상세히 다룸)

---

## 문제 해결

| 증상 | 해결 |
| ---- | ---- |
| 스킬이 인식되지 않음 | IDE에서 claude-workshop-lv2 폴더를 열었는지 확인 (File → Open Folder) |
| `/session1-claude-md`가 안 됨 | Claude Code 패널에서 `/` 입력 후 자동완성 목록 확인 |
| 퀴즈가 Phase A에서 나옴 | "STOP PROTOCOL을 따라줘"라고 리마인드 |
| 블록을 건너뛰고 싶음 | 시작 시 원하는 블록 번호를 선택하면 됨 |
| "완료"라고 했는데 퀴즈가 안 나옴 | 그 블록의 산출물이 아직 없다는 뜻. 튜터가 알려 준 Step을 하거나, 블록의 "막힐 때"에 적힌 대체 완료 조건을 확인 |

---

## 만든 사람

**김동일 (Dongil Kim)**

- Email: <hello@dongil.kim>
- LinkedIn: <https://www.linkedin.com/in/hellodongilkim/>
- GitHub: <https://github.com/hello-dongil-kim/>
