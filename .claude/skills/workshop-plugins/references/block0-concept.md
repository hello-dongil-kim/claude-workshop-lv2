# Block 0: Plugin 개념 + 탐색

## EXPLAIN

> 🎙️ **설명 대본 (이대로 말하듯, ≤6줄 — 낭독 금지, 요약만)**
> - Plugin은 Skills·Commands·Subagents·Hooks·MCP 서버를 하나로 묶어 설치·공유하는 단위다. 앱스토어의 앱과 같다.
> - 푸는 문제는 셋이다: 일일이 복사하는 수고, 이름 충돌, 버전 어긋남.
> - 설치하면 스킬 이름 앞에 `플러그인명:`이 붙는다(네임스페이스).
> - 설치하기 **전에** 출처와 안에 든 Hook·MCP·스크립트를 확인한다.
> - 실습: 설치된 플러그인 목록에서 `플러그인명:스킬명` 형식을 하나 찾는다.

### Plugin이란?

지금까지 배운 확장 기능들을 떠올려 보자:

| Session | 배운 것 | 역할 |
|---------|---------|------|
| 1 | CLAUDE.md | 프로젝트 규칙서 |
| 2 | Skills | 자동 로딩 지식 |
| 3 | MCP / Hooks | 외부 도구 연결 / 자동화 |
| 4 | Subagents / Agent Teams | 독립 위임 / 병렬 협업 |

이것들을 **하나의 패키지**로 묶어서 설치/공유할 수 있다면? 그것이 바로 **Plugin**이다.

**Plugin = Skills + Commands + Subagents + Hooks + MCP 서버를 하나의 패키지로 묶어 설치/공유하는 단위**

### 왜 Plugin이 필요한가?

**문제 1: 수동 세팅의 고통**
- 팀원 5명이 같은 Skill을 쓰려면, 5명 모두 SKILL.md를 복사하고 폴더를 만들어야 한다
- 누군가 빠뜨리면 작동이 안 되고, 버전이 달라지면 결과가 다르다

**문제 2: 네임스페이스 충돌**
- 두 사람이 각각 `write-prd`라는 Skill을 만들면 이름이 겹친다
- Plugin은 `pm-skills:write-prd`, `my-team:write-prd`처럼 **네임스페이스**로 구분한다

**문제 3: 버전 관리**
- Skill을 개선했는데, 팀원 중 절반은 구버전을 쓰고 있다
- Plugin은 마켓플레이스에서 갱신한다. `/plugin` → Marketplaces 탭에서 Update marketplace를 누르거나 자동 업데이트를 켠다(대부분 기본은 꺼짐). 팀원마다 설치·적용 버전은 따로 확인한다

### 설치/탐색 핵심 명령어

> 📌 **변동 정보 (최종 확인: 2026-12-17)** — 아래 플러그인 명령어 형식(`/plugin install` 등)과 매니페스트 위치(`plugin.json`은 `.claude-plugin/` 안)는 바뀔 수 있습니다. 최신값은 공식 문서(https://code.claude.com/docs)를 확인하세요.

| 명령어 | 설명 |
|--------|------|
| `/plugin` → Installed 탭 (VS Code: `/plugins`) | 현재 설치된 플러그인 목록 확인 |
| `/plugin marketplace add {URL 또는 폴더 경로}` | 마켓플레이스 추가 |
| `claude plugin validate {폴더 경로}` (터미널) | 내가 만든 플러그인·마켓플레이스 구조 검사 |
| `/plugin install {이름}@{마켓플레이스}` | 플러그인 설치 |
| `/plugin uninstall {이름}` | 플러그인 제거 |

설치하면 해당 Plugin 안의 모든 Skills, Commands, Subagents, Hooks, MCP 서버가 한 번에 사용 가능해진다.

> **⚠️ 안전 베이스라인:** 플러그인은 다른 사람의 Skills·Commands·Subagent를 한꺼번에 들여오는 것이다. **신뢰할 수 있는 마켓플레이스(출처가 분명한 GitHub 저장소)만 추가**한다. 회사에서 허용한 것인지, 자동으로 도는 Hook·외부로 잇는 MCP·스크립트가 들어 있는지 **설치 전에** 보고, 설치 뒤 목록(터미널 `/plugin` → Installed 탭, VS Code `/plugins`)에서 한 번 더 확인한다.

### 네임스페이스 규칙

Plugin을 설치하면 스킬명 앞에 **플러그인 이름이 네임스페이스로 붙는다**:

```
플러그인명:스킬명
```

예시:

- `pm-skills:write-prd` — pm-skills 플러그인의 PRD 작성 스킬
- `pm-skills:sprint-plan` — pm-skills 플러그인의 스프린트 계획 스킬
- `superpowers:brainstorming` — superpowers 플러그인의 브레인스토밍 스킬

이 규칙 덕분에 서로 다른 플러그인에 같은 이름의 스킬이 있어도 충돌하지 않는다.

> 📎 **더 보기** (`references/more.md`, 물으면 펼친다): 비유: 앱스토어 · Plugin의 구조

---

## EXECUTE

다음을 직접 실행해보세요:

**Step 1: 설치된 플러그인 확인**
```
/plugin
```
- 터미널: `/plugin` → Installed 탭 / VS Code: `/plugins`
- 현재 어떤 플러그인이 설치되어 있는지 확인
- 각 플러그인 안에 어떤 Skills/Commands가 포함되어 있는지 살펴보기

**Step 2: 네임스페이스 확인**
- 설치된 스킬 목록을 보면서 `플러그인명:스킬명` 형식을 확인
- 예: `pm-skills:write-prd`, `superpowers:brainstorming` 등

**Step 3: (선택) 마켓플레이스 둘러보기**
- 사용 가능한 마켓플레이스가 있다면 어떤 플러그인들이 있는지 탐색

> ✅ **이렇게 되면 성공:** 설치된 플러그인 목록(터미널 `/plugin` → Installed 탭, VS Code `/plugins`)을 보고, 스킬 이름이 `플러그인명:스킬명` 형식(네임스페이스)으로 표시되는 것을 한 개 이상 찾아내면 성공.

**막힐 때:**
- 설치된 플러그인이 하나도 없으면 정상이다. 목록 화면을 확인한 것으로 완료하고, 네임스페이스는 Block 1에서 플러그인을 설치한 뒤 확인한다.
- 목록이 안 열리면 환경을 확인한다. 터미널은 `/plugin` → Installed 탭, VS Code는 `/plugins`다.
- 회사 규정상 플러그인 설치가 막혀 있으면 개념만 읽고 넘어간다.

---
위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.

---

## QUIZ

**문제:** Plugin이 해결하는 핵심 문제는?

| 선택지 | 내용 |
|--------|------|
| A | 여러 프로젝트에서 같은 CLAUDE.md를 공유할 수 있게 한다 |
| B | 외부 API를 연결해준다 |
| C | Skills/Commands/Subagents 등 확장 기능을 패키지로 묶어 설치/공유/버전 관리를 통합한다 |

**정답:** C — Plugin은 여러 확장 기능(Skills, Commands, Subagents, Hooks, MCP 서버)을 하나의 패키지로 묶어서, 한 번의 설치로 전체 워크플로우를 배포하고, 네임스페이스로 충돌을 방지하며, Git 기반 버전 관리를 가능하게 한다. CLAUDE.md 공유는 Git 커밋으로, 외부 API 연결은 MCP의 역할이다.
- A 오답: CLAUDE.md 공유는 Git 커밋으로 해결한다 — Plugin의 핵심 목적이 아니다.
- B 오답: 외부 API 연결은 MCP의 역할이다 — Plugin은 확장 기능 패키징·배포 도구다.

**적용 문제 (시나리오):** 팀원 두 명이 각각 `write-prd` Skill을 만들었는데 이름이 똑같아 충돌한다. 두 사람 모두 `write-prd`라는 이름을 그대로 쓰고 싶다.

| 선택지 | 내용 |
|--------|------|
| A | 한 명이 스킬 이름을 `write-prd2`로 바꾼다 |
| B | 각자 자기 Plugin으로 묶으면 `팀A:write-prd`, `팀B:write-prd`처럼 네임스페이스로 구분된다 |
| C | 둘 중 하나를 삭제한다 |

**정답:** B — Plugin으로 묶으면 스킬 앞에 `플러그인명:`이 붙어, 같은 이름이라도 충돌하지 않고 둘 다 쓸 수 있다.
- A 오답: 충돌은 피하지만, 두 사람 모두 이름을 그대로 쓰겠다는 조건에 어긋난다.
- C 오답: 하나를 버리면 둘 다 살리려던 목적에 어긋난다.
