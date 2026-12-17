# Block 3: 프로젝트 구조 전체 맵

## EXPLAIN

> 🎙️ **설명 대본 (이대로 말하듯, ≤6줄 — 낭독 금지, 요약만)**
> - CLAUDE.md는 시작이다. 프로젝트에는 `.claude/` 폴더와 설정 파일이 더 있다.
> - CLAUDE.md는 네 위치에 둘 수 있고, 서로 덮어쓰지 않고 모두 합쳐져 읽힌다.
> - 규칙 문서와 설정 파일 모두 "팀 공유 + 개인 전용(`.local`)" 짝이다.
> - `skills/`는 일이 생겼을 때 꺼내는 절차, `rules/`는 늘 깔려 있는 규칙이다. 예전 `commands/`는 스킬에 합쳐졌다.
> - 실습: `.claude/` 안을 확인하고 두 폴더의 차이를 한 줄로 말해 본다.

### Claude Code 프로젝트의 전체 구조

CLAUDE.md는 시작일 뿐이다. Claude Code 프로젝트에는 더 많은 설정 파일과 확장 폴더가 있다. 전체 그림을 먼저 보고, 이후 세션에서 하나씩 파고들자.

```text
your-project/
├── CLAUDE.md              ← 팀 공통 규칙 (Git 커밋)
├── CLAUDE.local.md        ← 개인 규칙 (.gitignore에 직접 추가)
├── .mcp.json              ← MCP 서버 설정 (팀 공유, Git 커밋)
└── .claude/
    ├── settings.json      ← 권한 + Hook + 플러그인 설정 (Git 커밋)
    ├── settings.local.json ← 개인 권한 설정 (커밋하지 않음)
    ├── commands/          ← 슬래시 명령어 (예전 형식, 계속 동작)
    ├── rules/             ← 주제별 규칙 파일
    ├── skills/            ← 자동 트리거 워크플로우
    └── agents/            ← 독립 컨텍스트 서브에이전트
```

### CLAUDE.md 4가지 위치 — 어디에 둘 수 있나

CLAUDE.md는 위치에 따라 적용 범위가 다르다. 서로 덮어쓰지 않고 모두 합쳐져 로드된다. 읽히는 순서대로:

| 순서 | 위치 | Git | 적용 범위 | 용도 |
| ---- | ---- | --- | ---- | ---- |
| **1** | 관리 정책 CLAUDE.md | — | 조직 전체 (개인 해제 불가) | 조직 전체 보안·컴플라이언스 |
| **2** | `~/.claude/CLAUDE.md` | — | 내 모든 프로젝트 | 글로벌 — "항상 한국어 답변. 보고서는 마크다운 표 활용" |
| **3** | `./CLAUDE.md` | 커밋 | 팀 전원 적용 | 팀 공유 — "이 프로젝트는 SaaS 경쟁사 분석용. outputs/ 폴더에 저장" |
| **4** | `./CLAUDE.local.md` | 제외 | 개인만 적용 | 나만의 스타일·환경 — "내 테스트 폴더는 sandbox/" (비밀번호·토큰은 적지 않는다) |

> **커밋 전 확인:** `CLAUDE.local.md`는 저절로 Git에서 빠지지 않는다. 이 레포는 `.gitignore`에 넣어 두었다. 내 프로젝트에서는 직접 추가한다.
>
> **충돌 시 동작:** 모든 CLAUDE.md가 위 순서(넓은 범위 → 구체적인 범위)로 이어 붙어 로드된다. 같은 항목이 충돌하면 **더 구체적이고 나중에 읽힌 지시**를 따르는 경향이 있다. 딱 정해진 "강제력 순위"는 없으니, 충돌하는 규칙은 애초에 만들지 않는 것이 안전하다.

> **settings.json도 같은 원리:** 권한·Hook·플러그인 설정도 `settings.json`(Git 커밋, 팀 공유)과 `settings.local.json`(개인 전용, 커밋하지 않음)으로 나뉜다. 즉 **규칙 문서(CLAUDE.md)와 설정 파일(settings.json) 모두 "팀 공유 + 개인 전용" 2개 짝 구조**다. MCP 서버는 settings.json이 아니라 `.mcp.json`(팀 공유) 또는 `~/.claude.json`(개인)에 저장된다.

### .claude/ 폴더의 4가지 확장 폴더

| 폴더 | 역할 | 호출 방식 | 예시 (기획자용) |
| ---- | ---- | --------- | -------------- |
| **commands/** | 슬래시 명령어 (예전 형식) | `/명령어`, 또는 Claude가 맞다고 볼 때 | `/review-prd`, `/weekly-report` |
| **rules/** | 모듈화된 규칙 | `paths`가 없으면 매 세션, 있으면 그 경로를 다룰 때 | output-format.md, research-standards.md |
| **skills/** | 전문 워크플로우 | 대화 맥락에 따라 자동 트리거 | ux-research/, service-planning/ |
| **agents/** | 서브에이전트 | `@에이전트명`으로 호출 (독립 컨텍스트) | desk-researcher, meeting-scribe |

### skills/ vs rules/ — 헷갈리는 두 폴더

둘 다 `.md` 문서지만 쓰임이 다르다:

| 구분 | skills/ (예전 commands/) | rules/ |
| ---- | --------- | ------ |
| 로딩 시점 | `/이름`으로 부르거나 Claude가 맞다고 볼 때 | `paths`가 없으면 매 세션, 있으면 그 경로를 다룰 때 |
| 비유 | "이거 해줘" 버튼 | CLAUDE.md의 분리된 페이지 |
| 예시 | `/review-prd` → PRD 검토 프롬프트 실행 | research-standards.md → 리서치 품질 기준 항상 적용 |
| 특징 | 인자 전달 가능 (`/이름 인자`) | CLAUDE.md가 길어질 때 주제별로 분리 |

> **참고:** 커스텀 명령은 스킬에 통합됐다. `.claude/commands/x.md`와 `.claude/skills/x/SKILL.md`는 똑같이 `/x`를 만든다. commands/는 계속 동작하지만, 새로 만들 때는 skills/에 둔다. 수동 전용으로 쓰려면 SKILL.md에 `disable-model-invocation: true`를 넣는다.

**rules/는 CLAUDE.md의 확장**이다. CLAUDE.md가 200줄에 가까워지면, 주제별로 rules/ 파일로 분리하여 관리할 수 있다.

> 📎 **더 보기** (`references/more.md`, 물으면 펼친다): 이후 세션과의 연결 · CLAUDE.md 위치별 활용 예시

---

## EXECUTE

다음을 직접 실행해보세요:

**Step 1: 현재 프로젝트 구조 확인**

```text
.claude/ 폴더 안에 어떤 파일과 폴더가 있는지 보여줘
```

**Step 2: 쓸 수 있는 명령 확인**

- 입력창에 `/`만 입력해 자동완성 목록을 본다. 이 워크숍의 세션 명령이 보이면 된다. (보내지 말고 지운다.)

**Step 3: Rules 개념 확인**

```text
.claude/rules/ 폴더가 있는지 확인해줘.
있으면 어떤 규칙 파일이 있는지 보여줘.
```

- 없으면 정상 — 필요할 때 만들면 된다

> ✅ **이렇게 되면 성공:** `.claude/` 폴더의 구성(skills/ 등)을 Claude가 나열해 주고, skills/와 rules/의 차이를 내 말로 한 줄로 설명할 수 있으면 성공.

**막힐 때:**
- `commands/`나 `rules/` 폴더가 없으면 정상이다. 없다는 것을 확인하면 된다.
- `.claude/` 폴더가 파일 탐색기에 안 보여도 Step 1 프롬프트로 물으면 Claude가 보여준다.

---
위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.

---

## QUIZ

**문제:** .claude/ 폴더 안의 skills/와 rules/의 차이는?

| 선택지 | 내용 |
|--------|------|
| A | skills/는 Git에 커밋하고, rules/는 .gitignore에 넣는다 |
| B | skills/는 그 일을 할 때 꺼내는 절차이고, rules/는 작업 내내 깔려 있는 규칙이다 |
| C | skills/는 팀 공용이고, rules/는 개인 전용이다 |

**정답:** B — skills/는 `/이름`으로 부르거나 Claude가 맞다고 볼 때 펼쳐진다. rules/는 CLAUDE.md를 주제별로 나눈 것이라 `paths`가 없으면 매 세션, 있으면 그 경로를 다룰 때 읽힌다. 둘 다 Git 커밋 대상이고 팀 공용이다.
- A 오답: 둘 다 Git 커밋 대상이다 — 커밋 여부로 갈리는 건 settings.json vs settings.local.json이다.
- C 오답: 둘 다 팀 공용이다 — 개인 전용은 `.local` 짝(예: settings.local.json, CLAUDE.local.md)이다.

**적용 문제 (시나리오):** CLAUDE.md가 190줄까지 늘어났는데, "리서치 품질 기준"이 길어 더 늘 것 같다. 이 기준은 매 세션 항상 적용돼야 한다.

| 선택지 | 내용 |
|--------|------|
| A | 리서치 품질 기준을 `.claude/skills/research/SKILL.md`로 옮긴다 |
| B | 리서치 품질 기준을 `.claude/rules/research-standards.md`로 분리한다(`paths` 없이) |
| C | 그냥 CLAUDE.md에 계속 적어 250줄까지 늘린다 |

**정답:** B — 매 세션 자동 적용돼야 하는 규칙이므로 rules/로 분리한다. `paths`가 없는 규칙은 매 세션 읽히면서 CLAUDE.md를 200줄 이하로 유지할 수 있다.
- A 오답: 스킬은 관련 있다고 볼 때만 펼쳐진다 — "항상 적용"이라는 요건과 맞지 않는다.
- C 오답: 200줄을 넘기면 뒤쪽 규칙 준수율이 떨어진다 — 분리가 정답.
