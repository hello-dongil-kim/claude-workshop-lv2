# Block 1: 실습 — 플러그인 체험 + 나만의 Skill 만들기

## EXPLAIN

> 🎙️ **설명 대본 (이대로 말하듯, ≤6줄 — 낭독 금지, 요약만)**
> - 반복 프롬프트 하나를 골라 Skill로 만든다. Session 2의 5요소로 요청한다.
> - 계층: CLAUDE.md → Skills → Hooks + MCP → Subagents → Agent Teams → Plugins. 아래에서 위로 쌓았다.
> - 만든 Skill을 플러그인 하나로 묶어 로컬에 설치한다. 폴더와 JSON은 Claude가 만든다.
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

### 실습 과제: 나만의 첫 번째 Skill 만들기

Session 1~4에서 배운 것을 종합하여, **자신의 업무에 적용할 Skill 1개**를 직접 만들어 본다.

**Skill 설계 3단계:**

**1단계: 반복 프롬프트 선정**
- 자신이 Claude에게 자주 요청하는 것 중 가장 반복적인 프롬프트 1개를 고른다
- 예: "회의록 정리해줘", "PRD 초안 써줘", "경쟁사 비교해줘", "사용자 인터뷰 정리해줘"

**2단계: Claude에게 5요소로 요청**
```text
{작업명} Skill을 만들어줘.
Session 2에서 다룬 skill-template.md(.claude/skills/session2-skills/templates/skill-template.md)를 참고해서 .claude/skills/ 에 생성해줘.

작업 정의: {이 Skill이 할 일}
트리거 상황: {키워드 3~5개}
규칙: {핵심 규칙}
톤: {결과물 말투}
결과물 형태: {산출물 구조}
```

**3단계: 품질 체크 + 테스트**
- description에 트리거 키워드가 있는지 확인
- 1 Skill = 1 역할인지 확인
- 자동 호출 + `/스킬명` 수동 호출 테스트

> 📎 **더 보기** (`references/more.md`, 물으면 펼친다): 기획 조직에서의 Plugin 활용 시나리오 · 실전 사례 참고: 다른 사람들은 이런 Skill을 만들었다 · (선택) 캡스톤 과제 — 나의 3-Skill 워크플로우 설계

---

## EXECUTE

다음을 직접 실행해보세요:

**Step 1: 플러그인 설치 체험**
- 설치 목록으로 현재 상태 확인 (터미널: `/plugin` → Installed 탭 / VS Code: `/plugins`)
- 사용 가능한 플러그인 중 하나를 설치해 보기 (설치 후 스킬 목록 변화 확인)

**Step 2: 나만의 Skill 만들기 (최종 실습)**
1. 가장 자주 반복하는 프롬프트 1개를 선정
2. `.claude/skills/{스킬명}/SKILL.md` 파일 작성
   - description에 트리거 키워드를 포함시킬 것
   - 역할, 작업 규칙, 산출물 형식을 구체적으로 정의할 것
3. 파일 저장

**Step 3: 테스트**
- 트리거 키워드로 대화를 시작하여 스킬이 자동 로딩되는지 확인
- 산출물이 의도한 형식대로 나오는지 확인

**Step 4: 내 Skill을 플러그인으로 묶어 로컬 설치 (처음부터 끝까지 완주)**

Step 2에서 만든 Skill 1개를 **플러그인 1개로 묶어 로컬에 설치**하는 전체 흐름을 한 번 완주한다. Claude에게 아래처럼 시키면 된다(직접 폴더/JSON을 만들 필요 없다):

```text
방금 만든 {스킬명} Skill을 플러그인으로 묶어줘.
@templates/plugin-template.md 를 참고해서:
1. {marketplace-name}/ 폴더를 만들고, .claude-plugin/marketplace.json (name, owner.name, plugins 목록 — 항목마다 name과 source: "./{plugin-name}") 생성
2. 그 안에 {plugin-name}/ 폴더를 만들고, .claude-plugin/plugin.json (name, description, version) 생성
3. {plugin-name}/skills/ 아래로 내 SKILL.md를 옮겨 배치
4. 마켓플레이스 폴더를 추가하고 플러그인을 설치하는 명령을 알려줘 (/plugin marketplace add {마켓플레이스 폴더 경로}, /plugin install {plugin-name}@{marketplace-name})
```

- Claude가 만든 폴더 구조를 확인한다: 마켓플레이스 폴더의 `.claude-plugin/marketplace.json`(카탈로그)이 있고, 플러그인 폴더에는 `plugin.json`이 `.claude-plugin/` **안**에, `skills/`는 플러그인 **루트**에 있어야 한다.
- 안내받은 명령으로 로컬 설치한 뒤, 설치 목록(`/plugin` → Installed 탭)에 내 플러그인이 보이는지, 스킬이 `{플러그인명}:{스킬명}` 네임스페이스로 호출되는지 확인한다.

> ✅ **이렇게 되면 성공:** 내 Skill이 들어간 플러그인이 설치 목록(`/plugin` → Installed 탭)에 뜨고, 해당 스킬을 `{플러그인명}:{스킬명}`으로 호출했을 때 정상 작동하면 — 스킬 제작부터 플러그인 패키징·로컬 설치까지 완주한 것이다.

**막힐 때:**
- `/plugin marketplace add`가 실패하면 그 폴더에 `.claude-plugin/marketplace.json`이 있는지, `source`가 플러그인 폴더를 가리키는지 본다.
- 설치 목록에 내 플러그인이 안 보이면 `plugin.json`이 `.claude-plugin/` 안에 있는지, `skills/`가 플러그인 루트에 있는지 본다.
- 설치해 볼 플러그인이 없거나 회사 규정으로 설치가 막혀 있으면 Step 1과 Step 4는 건너뛴다. Step 2~3(내 Skill을 만들고 자동 로딩 확인)까지를 완료로 한다.
- Skill이 자동으로 안 켜지면 description의 키워드부터 본다(Session 2 Block 2).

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

**적용 문제 (시나리오):** UX 리서치 팀 5명이 "리서치 브리프 Skill + 인터뷰 가이드 Command + 인사이트 분석 Subagent"를 모두 똑같이 쓰게 하고, 앞으로 개선판도 한 번에 동기화하고 싶다.

| 선택지 | 내용 |
|--------|------|
| A | 5명에게 각 파일을 메신저로 보내 각자 폴더에 복사하게 한다 |
| B | 세 가지를 하나의 Plugin으로 묶어 마켓플레이스에 올리고, 팀원은 `/plugin install` 한 번으로 설치한다 |
| C | 한 명의 `.claude/` 폴더 전체를 압축해 나눠준다 |

**정답:** B — 여러 확장 기능을 한 번에 배포·버전 관리하는 것이 Plugin의 핵심 용도다. 설치는 한 번, 개선판은 마켓플레이스 업데이트(`/plugin` → Marketplaces 탭, 또는 자동 업데이트)로 전원 동기화된다.
- A 오답: 수동 복사는 빠뜨림·버전 어긋남이 생기고, 개선판 동기화가 어렵다.
- C 오답: 폴더 통째 공유는 불필요한 개인 설정까지 섞이고 네임스페이스·버전 관리가 안 된다.
