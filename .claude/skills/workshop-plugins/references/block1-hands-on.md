# Block 1: 실습 — 플러그인 체험 + 나만의 Skill 만들기

## EXPLAIN

> 🎙️ **설명 대본 (이대로 말하듯, ≤6줄 — 낭독 금지, 요약만)**
> - 재료는 Session 2에서 만든 내 Skill이다. 없으면 거기서 하나 만들고 온다.
> - 계층: CLAUDE.md → Skills → Hooks + MCP → Subagents → Agent Teams → Plugins. 아래에서 위로 쌓았다.
> - Skill 폴더를 통째로 **복사**해 플러그인 하나로 묶고 로컬에 설치한다. 폴더와 JSON은 Claude가 만든다.
> - 확인할 것: `plugin.json`은 `.claude-plugin/` 안, `skills/`는 플러그인 루트.
> - 설치 뒤 `{플러그인명}:{스킬명}`으로 호출되면 완주다.

### 전체 확장 기능 계층 구조

Session 1부터 Workshop까지 배운 모든 것의 계층 관계:

```text
Plugins (배포/패키징)
  └ Agent Teams (병렬 협업)
    └ Subagents (독립 위임)
      └ Hooks (자동화) + MCP (도구 연결)
        └ Skills (자동 로딩 지식)
          └ CLAUDE.md (기본)
```

아래에서 위로 쌓아 올린 것이다:

1. **CLAUDE.md** — 프로젝트 규칙을 정의하고
2. **Skills** — 전문 지식을 자동 로딩하고
3. **Hooks + MCP** — 외부 도구를 연결하고 자동화하고
4. **Subagents** — 독립된 작업을 위임하고
5. **Agent Teams** — 여러 에이전트가 협업하고
6. **Plugins** — 이 모든 것을 패키지로 묶어 배포한다

### 실습 과제: 내 Skill을 플러그인으로 묶기

재료는 **S2 Block 2에서 만든 Skill**이다. 새로 만들지 않는다. 아직 없으면 S2 Block 2의 5요소 프롬프트로 하나 만들고 온다.

> 📎 **더 보기** (`references/more.md`, 물으면 펼친다): 기획 조직에서의 Plugin 활용 시나리오 · Skill 가상 예시 두 가지 · (선택) 캡스톤 과제 — 나의 3-Skill 워크플로우 설계

---

## EXECUTE

다음을 직접 실행해보세요:

**Step 1: (선택) 플러그인 설치 체험**
- 설치 목록으로 현재 상태 확인 (터미널: `/plugin` → Installed 탭 / VS Code: `/plugins`)
- 회사에서 허용한 플러그인이 있으면, 설치 전에 출처와 포함된 Hook·MCP·스크립트를 보고 하나 설치해 본다. 없으면 Step 2로 간다

**Step 2: 묶을 Skill 고르기**
- S2에서 만든 Skill 하나를 고르고 경로(`.claude/skills/{스킬명}/`)를 확인한다
- 1 Skill = 1 역할인지, 안에 개인 정보나 비밀번호·토큰이 없는지 본다

**Step 3: 묶기 전 확인**
- 평소 말투로 부탁하거나 `/스킬명`으로 불러, 정한 형식대로 나오는지 한 번 본다

**Step 4: 내 Skill을 플러그인으로 묶어 로컬 설치 (처음부터 끝까지 완주)**

Step 2에서 고른 Skill 1개를 **플러그인 1개로 묶어 로컬에 설치**하는 전체 흐름을 한 번 완주한다. Claude에게 아래처럼 시키면 된다(직접 폴더/JSON을 만들 필요 없다):

```text
{스킬명} Skill을 플러그인으로 묶어줘.
.claude/skills/workshop-plugins/templates/plugin-template.md 를 참고해서:
1. {marketplace-name}/ 폴더를 만들고, .claude-plugin/marketplace.json (name, owner.name, plugins 목록 — 항목마다 name과 source: "./{plugin-name}") 생성
2. 그 안에 {plugin-name}/ 폴더를 만들고, .claude-plugin/plugin.json (name, description, version) 생성
3. .claude/skills/{스킬명}/ 폴더 전체(references/ 등 포함)를 {marketplace-name}/{plugin-name}/skills/{스킬명}/ 로 복사. 원본은 그대로 두고, 같은 폴더가 이미 있으면 덮어쓰지 말고 알려줘
4. claude plugin validate ./{marketplace-name} 로 구조를 검사
5. 마켓플레이스 폴더를 추가하고 플러그인을 설치하는 명령을 알려줘 (/plugin marketplace add ./{marketplace-name}, /plugin install {plugin-name}@{marketplace-name})
```

- Claude가 만든 폴더 구조를 확인한다: 마켓플레이스 폴더의 `.claude-plugin/marketplace.json`(카탈로그)이 있고, 플러그인 폴더에는 `plugin.json`이 `.claude-plugin/` **안**에, `skills/`는 플러그인 **루트**에 있어야 한다.
- 설치: 터미널은 안내받은 명령, VS Code는 `/plugins` → Marketplaces 탭에서 폴더 경로 추가 → Plugins 탭에서 **Install locally**. 데스크톱 앱은 먼저 터미널의 이 폴더에서 `claude plugin marketplace add ./{marketplace-name}`으로 등록한 뒤(같은 컴퓨터의 설정을 함께 읽는다), Code 탭의 로컬 세션에서 입력창 옆 **+** → Plugins로 찾아 설치한다.
- 설치한 뒤, 설치 목록(`/plugin` → Installed 탭)에 내 플러그인이 보이는지, 스킬이 `{플러그인명}:{스킬명}` 네임스페이스로 호출되는지 확인한다.

> ✅ **이렇게 되면 성공:** 내 Skill이 들어간 플러그인이 설치 목록(`/plugin` → Installed 탭)에 뜨고, 해당 스킬을 `{플러그인명}:{스킬명}`으로 호출했을 때 정상 작동하면 — 스킬 제작부터 플러그인 패키징·로컬 설치까지 완주한 것이다.

**막힐 때:**
- `/plugin marketplace add`가 실패하면 그 폴더에 `.claude-plugin/marketplace.json`이 있는지, `source`가 플러그인 폴더를 가리키는지 본다.
- 설치 목록에 내 플러그인이 안 보이면 `plugin.json`이 `.claude-plugin/` 안에 있는지, `skills/`가 플러그인 루트에 있는지 본다.
- 설치해 볼 외부 플러그인이 없으면 Step 1만 건너뛴다. **회사 규정으로 설치 자체가 막혀 있을 때만** Step 4도 건너뛰고 Step 2~3까지를 완료로 한다.
- 터미널에서 `claude`를 찾을 수 없다고 나오면 검사(4번)는 건너뛰고 폴더 구조를 눈으로 확인한다. 데스크톱 앱만 있어 마켓플레이스 등록 명령도 쓸 수 없으면 설치는 건너뛰고, 폴더 구조 확인과 원본 스킬(`/{스킬명}`) 실행까지를 완료로 한다.
- Skill이 자동으로 안 켜지면 description부터 본다(Session 2 Block 2).

---
위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.

---

## QUIZ

**문제:** 이 커리큘럼에서 배운 확장 기능의 계층 순서로 올바른 것은?

| 선택지 | 내용 |
|--------|------|
| A | CLAUDE.md → Skills → Hooks + MCP → Subagents → Agent Teams → Plugins |
| B | CLAUDE.md → Hooks + MCP → Skills → Subagents → Agent Teams → Plugins |
| C | CLAUDE.md → Skills → Subagents → Hooks + MCP → Agent Teams → Plugins |

**정답:** A — CLAUDE.md(기본 규칙)를 기반으로, Skills(자동 로딩 지식) → Hooks + MCP(자동화 + 외부 도구) → Subagents(독립 위임) → Agent Teams(병렬 협업) → Plugins(배포/패키징) 순서로 계층이 쌓인다. 아래에서 위로, 단순한 것에서 복잡한 것으로 확장해가는 구조다.
- B 오답: Skills가 Hooks/MCP보다 먼저 쌓이는 기초층이다 — 순서가 뒤바뀌었다.
- C 오답: Hooks/MCP는 Subagents보다 아래층이다 — 자동화·도구 연결이 위임보다 먼저다.

**적용 문제 (시나리오):** UX 리서치 팀 5명이 "리서치 브리프 Skill + 인터뷰 가이드 Command + 인사이트 분석 Subagent"를 모두 똑같이 쓰게 하고, 앞으로 개선판도 같은 경로로 배포하고 싶다.

| 선택지 | 내용 |
|--------|------|
| A | 5명에게 각 파일을 메신저로 보내 각자 폴더에 복사하게 한다 |
| B | 세 가지를 하나의 Plugin으로 묶어 마켓플레이스에 올리고, 팀원마다 설치한 뒤 적용 버전을 확인한다 |
| C | 한 명의 `.claude/` 폴더 전체를 압축해 나눠준다 |

**정답:** B — 여러 확장 기능을 한 번에 배포·버전 관리하는 것이 Plugin의 핵심 용도다. 등록 → 팀원별 설치 → 활성화 확인 순으로 하고, 개선판은 새 버전을 올린 뒤 마켓플레이스 업데이트(수동 또는 자동 업데이트 켜기)로 받는다. 각자 적용된 버전은 설치 목록에서 확인한다.
- A 오답: 수동 복사는 빠뜨림·버전 어긋남이 생기고, 개선판을 다시 나눠 주기 어렵다.
- C 오답: 폴더 통째 공유는 불필요한 개인 설정까지 섞이고 네임스페이스·버전 관리가 안 된다.
