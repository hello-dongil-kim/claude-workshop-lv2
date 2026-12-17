# Block 1: Subagent 설계

## EXPLAIN

> 🎙️ **설명 대본 (이대로 말하듯, ≤6줄 — 낭독 금지, 요약만)**
> - Subagent는 `.claude/agents/<이름>.md` 파일 하나로 정의한다. Skill처럼 폴더가 아니다.
> - frontmatter에 name, description, model, tools를 적는다. name이 호출명이다.
> - 보조 작업은 대부분 `sonnet`이면 충분하다.
> - 도구는 필요한 것만 준다. 파일을 고치는 일은 Plan mode에서 먼저 보고받는다.
> - 실습: desk-researcher를 만들고 → `@` 목록에서 확인하고 → 호출해 정해진 형식의 결과를 받는다.

### 기획자용 Subagent 설계하기

Subagent는 `.claude/agents/<이름>.md` — 즉 `.claude/agents/` 폴더 안의 **단일 마크다운 파일** 하나로 정의한다. (Skill처럼 폴더+SKILL.md로 만드는 것이 아니다.) 이 `.md` 파일에 **에이전트 전용 frontmatter 필드**(name, description 등)를 넣으면 Subagent로 동작한다. 하위 폴더에 둘 수도 있지만, 표준은 `.claude/agents/` 바로 아래 평평한 `.md` 파일이다.

### frontmatter 필드 설명

| 필드 | 값 | 설명 |
|------|-----|------|
| `name` | `desk-researcher` | 에이전트 호출명. `@` 입력 후 목록에서 선택 (직접 입력은 `@agent-desk-researcher`) |
| `description` | 하는 일 + 맡길 상황 | 언제 이 에이전트가 활성화되는지 기술 |
| `model` | `sonnet` | 사용할 모델. `opus`·`sonnet`·`haiku`·`fable`, 메인 대화와 같게 하려면 `inherit` |
| `maxTurns` | `15` | 에이전트가 자율적으로 수행할 수 있는 최대 턴 수 |
| `tools` | `WebSearch` | 에이전트가 사용할 수 있는 도구 목록 |

### model 필드 선택 기준

| 모델 | 용도 | 비용 |
|------|------|------|
| `opus` | 복잡한 판단, 전략 수립, 고품질 문서 작성 | 높음 |
| `sonnet` | 리서치, 요약, 데이터 정리, 일반 보조 작업 | 중간 |
| `haiku` | 단순 반복 작업, 포맷 변환, 분류 | 낮음 |

**원칙:** Subagent는 메인 Claude의 보조 역할이므로, 대부분 `sonnet`이면 충분하다. 비용 대비 품질이 가장 균형 잡힌 선택이다.

> **⚠️ 안전 베이스라인:** 에이전트에는 **필요한 도구만 최소로** 부여한다(리서치형은 보통 읽기·검색 위주). 파일을 만들거나 고치는 작업까지 위임할 때는, 처음에는 Plan mode에서 **무엇을 할지 먼저 보고받고** 확인한 뒤 실행 권한을 주는 것이 안전하다.

### 설계 시 고려사항 3가지

| 항목 | 질문 | 예시 |
|------|------|------|
| **역할** | 이 에이전트는 무엇을 전문으로 하는가? | 데스크 리서치, 회의록 정리, 데이터 분석 |
| **원칙** | 작업 시 반드시 지켜야 할 규칙은? | 출처 표기, 사실/의견 구분, 한국어 작성 |
| **산출물 형식** | 결과를 어떤 구조로 받고 싶은가? | 핵심 발견 → 상세 분석 → 출처 → 한계 |

> 📎 **더 보기** (`references/more.md`, 물으면 펼친다): desk-researcher 에이전트 설계 예시 · 기획자가 만들 수 있는 Subagent 예시 · 자주 발생하는 문제와 해결법

---

## EXECUTE

아래는 **처음부터 끝까지 한 번 완주**하는 흐름이다. `desk-researcher`로 따라 한 뒤, 같은 방식으로 본인 업무용 에이전트를 만들면 된다.

**Step 1: 에이전트 정의 파일 생성**

Claude에게 이렇게 요청한다(예시는 desk-researcher):

```text
.claude/skills/session4-agents/templates/subagent-template.md 를 참고해서 .claude/agents/desk-researcher.md 파일을 만들어줘. 같은 이름이 이미 있으면 덮어쓰지 말고 알려줘.
역할: 데스크 리서치 — 주어진 주제를 조사해 구조화된 요약본을 반환
맡길 상황(description): 시장·경쟁사·트렌드 조사를 요청할 때
model: sonnet / tools: WebSearch
산출물: 핵심 발견 3~5개 → 상세 분석 → 출처 → 한계 순서
```

- Claude가 만든 `.md` 파일을 열어 frontmatter(name/description/model/tools)를 검토한다.
- 요약을 대화로 돌려받는 일이라 `WebSearch`면 된다. 내 파일을 읽어야 하면 `Read`, 파일로 저장해야 하면 `Write`를 그때 더한다.
- **핵심: YAML 문법을 몰라도 된다. Claude에게 시키고 결과만 검토하면 된다.**

**Step 2: 목록에 떴는지 확인**

```text
@
```

- 입력창에 `@`만 입력하면 자동완성 목록이 뜬다. 방금 만든 `desk-researcher`가 목록에 보이는지 확인한다. 안 보이면 아래 "막힐 때"를 본다. (`/agents`는 최신 버전에서 목록 화면을 열지 않는다.)

**Step 3: `@`로 호출해서 결과 받기**

```text
@agent-desk-researcher 국내 AI 노트 앱 시장 동향을 조사해서 요약해줘
```

- `@` 입력 후 목록에서 `desk-researcher`를 골라도 된다. 이때는 `@"desk-researcher (agent)"` 형태로 들어간다.

- 에이전트가 **별도 컨텍스트**에서 조사하고, 메인 대화에는 정해진 형식(핵심 발견 → 상세 → 출처 → 한계)의 요약본만 돌아오는지 확인한다.
- 결과가 기대와 다르면: "역할 설명을 이렇게 바꿔줘", "tools에 Read도 추가해줘" 등으로 정의 파일을 수정하고 다시 호출한다.

**Step 4: 내 업무용으로 한 번 더**

- 위 1~3단계를 **본인 업무에 맞는 에이전트**(예: `meeting-scribe`, `competitor-scout`)로 한 번 더 반복한다.

> ✅ **이렇게 되면 성공:** `.claude/agents/<이름>.md`를 만든 뒤 `@` 자동완성 목록에 그 이름이 보이고, `@agent-<이름> [지시]`(또는 목록에서 선택)로 호출했을 때 정의한 산출물 형식대로 결과가 돌아오면 — 생성→호출→결과 확인까지 완주한 것이다.

**막힐 때:**
- `@` 목록에 안 보이면 경로가 `.claude/agents/{에이전트명}.md`인지 확인한다. 새 파일은 보통 몇 초 안에 인식된다. 그래도 안 보이면 Claude Code를 다시 시작한 뒤 호출한다.
- `@agent-에이전트명`으로 호출이 안 되면 frontmatter의 `name`과 호출명이 글자까지 같은지 본다(하이픈·밑줄).
- 에이전트가 도구를 못 쓰면 frontmatter의 `tools:`에 필요한 도구가 있는지 본다.
- 그래도 안 되면 Claude에게 "정의 파일을 확인하고 문제를 찾아줘"라고 시킨다. 단계별 문구는 `references/more.md`의 "자주 발생하는 문제와 해결법"에 있다.

---
위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.

---

## QUIZ

**문제:** Subagent의 model 필드를 `sonnet`으로 설정하는 가장 적절한 이유는?

| 선택지 | 내용 |
|--------|------|
| A | 보조 작업에는 비용 대비 품질이 균형 잡힌 모델이 적합하므로 |
| B | sonnet이 Subagent 전용으로 최적화된 모델이라서 |
| C | opus보다 응답 속도가 빨라 리서치에 유리하므로 |

**정답:** A — Subagent는 메인 Claude의 보조 역할이므로, 대부분의 리서치/요약/정리 작업에는 sonnet의 성능이면 충분하다. opus도 사용 가능하지만 비용이 높아, 복잡한 판단이 필요한 경우에만 선택한다.
- B 오답: sonnet은 Subagent 전용 모델이 아니다 — 메인 대화에서도 쓰는 범용 모델이다.
- C 오답: 속도가 선택 이유는 아니다 — 핵심은 비용 대비 품질의 균형이다.

**적용 문제 (시나리오):** `desk-researcher.md`를 만들었는데 `@agent-desk-researcher`로 불러도 반응이 없다. 정의 파일의 `name`은 `desk_researcher`로 되어 있다.

| 선택지 | 내용 |
|--------|------|
| A | model을 opus로 올린다 |
| B | frontmatter의 `name`을 호출명과 똑같이(`desk-researcher`) 맞춘다 |
| C | maxTurns를 더 크게 늘린다 |

**정답:** B — `@agent-` 뒤에 쓰는 이름과 frontmatter의 `name`이 정확히 일치해야 호출된다(언더스코어/하이픈 불일치가 흔한 원인). 이름을 맞추면 해결된다.
- A 오답: model은 품질·비용에 영향을 줄 뿐, 호출 여부와 무관하다.
- C 오답: maxTurns는 작업 분량 한도일 뿐, 이름 불일치로 안 불리는 문제와 무관하다.
