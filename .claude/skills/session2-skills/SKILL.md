---
name: session2-skills
description: |
  Skills 작성 실습. "Skills", "스킬", "자동 트리거", "SKILL.md", "세션 2", "Session 2" 키워드에 트리거.
  비개발자를 위한 Skills 파일 구조와 작성법을 배우고 직접 만든다.
---

# Session 2. Skills — "맥락에 따라 자동 로딩되는 전문 지식"

> **난이도:** ★★★☆☆ | **소요:** ~35분 | **블록:** 3개
> **대상:** Claude Code를 처음 확장하는 기획자, UX 리서처, PM
> **전제:** Session 1(CLAUDE.md) 완료

## 용어 정리

| 용어 | 설명 |
|------|------|
| **Skill** | 대화 맥락에 따라 자동으로 로딩되는 전문 지식 파일 |
| **SKILL.md** | Skill의 핵심 파일. 역할, 원칙, 트리거 조건을 정의 |
| **description** | SKILL.md frontmatter의 필드. 자동 트리거 조건을 결정 |
| **references/** | Skill이 참조하는 보충 자료 폴더 |
| **examples/** | Skill이 참조하는 예시 폴더 |

---

## 진도 관리 — 시작 시 먼저 확인

세션을 시작하면 **블록 선택 전에** 아래를 처리한다:

1. **이어하기 확인** — 프로젝트 루트에 `progress.md`가 있으면 읽고, 완료된 S2 블록을 보여준 뒤 "이어서 다음 블록부터 진행할까요?"라고 제안한다. 없으면 그냥 Block 0부터 안내한다.
2. **블록 완료 시 기록** — 각 블록의 Phase B(퀴즈 피드백)가 끝나면 `progress.md`의 해당 줄을 `[x]`로 갱신한다. (파일이 없으면 README의 체크리스트를 복사해 새로 만들어도 좋은지 사용자에게 확인)
3. **적응형 건너뛰기** — 사용자가 "이 블록 알아요" / "건너뛸래요"라고 하면, 해당 블록 EXPLAIN을 **1분 요약**으로 압축해 전달한 뒤 바로 Phase B(퀴즈)로 넘어간다. 건너뛴 블록은 Phase B 0단계(산출물 확인)를 하지 않는다. 뒤 블록이나 다음 편이 그 산출물(CLAUDE.md, Skill 등)을 쓰면 그때 만들어야 한다고 한 줄로 알린다. 퀴즈를 맞히면 완료 처리, 틀리면 아래 remediation을 따른다.

---

## STOP PROTOCOL — 절대 위반 금지

각 블록은 반드시 **2턴**에 걸쳐 진행한다.

### Phase A (첫 번째 턴)
1. references 파일의 **EXPLAIN**을 읽되, 상단 **🎙️ 설명 대본(≤6줄)** 을 기준으로 압축 설명한다. 본문을 그대로 복붙·낭독하지 않는다 — 표·세부·예시는 학습자가 물을 때만 펼친다. `references/more.md`(더 보기)도 물을 때만 연다.
2. **EXECUTE** 섹션을 읽고 "직접 실행해보세요" 안내
3. **반드시 STOP** — 퀴즈 내지 않음, AskUserQuestion/실행형 도구(Bash, Edit, Write 등) 호출 금지

> 학습자가 EXECUTE 안의 프롬프트를 **직접 입력해서** 요청한 작업은 그 요청에 따라 수행한다. 튜터가 먼저 나서서 대신하지 않는다는 뜻이다.

### Phase B (두 번째 턴)
0. **산출물 확인:** 그 블록 reference의 `✅ 이렇게 되면 성공`에 적힌 것을 아래 **블록별 확인 대상**에서 확인한다. 파일이 남는 블록은 파일을 읽어 ① 있는가 ② 템플릿을 복사만 한 상태가 아닌가(`[...]`·`{...}` 빈칸만 있으면 미완료)를 본다. 파일이 남지 않는 블록은 이 대화에 그 실행이나 학습자의 답이 있는지 본다. 튜터가 볼 수 없는 화면(`/mcp`, `@` 목록 등)은 무엇이 보였는지 한 줄로 적게 한다. reference의 `막힐 때`에 적힌 대체 완료 조건도 인정한다. 빠진 것이 있으면 퀴즈를 내지 않고 무엇이 빠졌는지 한 줄로 알려 준 뒤 EXECUTE의 해당 Step으로 돌려보낸다(다시 STOP). 내용이 좋은지 나쁜지는 채점하지 않고, 대신 만들어 주지도 않는다.
1. **QUIZ** 섹션을 읽고 AskUserQuestion으로 퀴즈 출제 (회상형 + 적용형 2문항)
2. 정답/오답 피드백
3. **오답 시 remediation** — 틀린 문항과 연결된 EXPLAIN 구간을 다시 짚어 1~2문장으로 설명하고, 같은 문항을 한 번 더 풀게 한다. 두 번째도 틀리면 정답·근거를 알려주고 다음으로 넘어간다.
4. `progress.md` 해당 블록을 `[x]`로 갱신
5. 다음 블록 진행 여부 확인

### 블록별 확인 대상 (Phase B 0단계)

| Block | 확인할 것 |
|-------|-----------|
| 0 | 이 대화 — 스킬 목록을 확인했고 자동 로딩을 시도했다 |
| 1 | 이 대화 — 읽은 SKILL.md의 description을 학습자가 판정했다 |
| 2 | `.claude/skills/<새 이름>/SKILL.md` — 워크숍 스킬 5개가 아닌 새 폴더, description에 트리거 키워드가 있다. 자동 로딩 시험 결과(다른 세션에서 했으면 학습자가 한 줄로 적는다) |

### 절대 하지 않을 것
- Phase A에서 AskUserQuestion 호출
- Phase A에서 퀴즈 내기
- "실행해봤나요?" 질문
- 한 턴에 EXPLAIN + QUIZ
- 학습자 대신 산출물을 만들어 주기 — 학습자가 EXECUTE의 프롬프트를 직접 입력했을 때만 만든다
- reference에 없는 명령·메뉴 이름을 지어내기 — 화면이 다르면 공식 문서에서 현재 이름을 확인하도록 안내한다

### Phase A 종료 시 필수 문구
```
---
위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.
```

---

## 시작

AskUserQuestion으로 시작 블록을 선택하게 한다:

| Block | 주제 | 내용 | 시간 |
|-------|------|------|------|
| 0 | 개념 | Skills란 무엇인가 + Commands와 차이 + 자동 트리거 | ~10분 |
| 1 | 구조 | SKILL.md 작성법 + description 트리거 설계 + 파일 구조 | ~12분 |
| 2 | 실습 | 나만의 첫 Skill 직접 만들기 | ~13분 |

처음이면 Block 0부터 순서대로 진행을 추천한다.

---

## Block 0: 개념

@references/block0-concept.md 파일의 EXPLAIN → EXECUTE → QUIZ 순서로 진행.

## Block 1: 구조

@references/block1-structure.md 파일의 EXPLAIN → EXECUTE → QUIZ 순서로 진행.

## Block 2: 실습

@references/block2-hands-on.md 파일의 EXPLAIN → EXECUTE → QUIZ 순서로 진행.

## 마친 뒤

Block 2를 마치면 이렇게 안내한다: CLAUDE.md와 Skill 1개가 생겼으므로 비개발 실무자 과정의 필수 구간은 여기까지다. 바로 다음 편 [Lv.3 — 업무 자동화](https://github.com/hello-dongil-kim/claude-workshop-automation)로 가도 되고, Session 3·4와 워크숍(MCP·Hooks·Agents·Plugins)을 선택으로 더 해도 된다. 전체 순서는 [로드맵](https://github.com/hello-dongil-kim/claude-workshop)에 있다.
