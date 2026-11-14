# Workshop. Plugins — 더 보기

> 블록 본문에서 뺀 참고 내용이다. 튜터는 학습자가 물을 때만 해당 절을 펼친다. 퀴즈 범위가 아니다.

## Block 0 · 비유: 앱스토어

| 비유 | 실제 |
|------|------|
| 앱스토어에서 앱 검색 | Marketplace에서 플러그인 검색 |
| 앱 설치 (한 번 탭) | `/plugin install` (한 번 실행) |
| 앱 안에 여러 기능이 묶여 있음 | 플러그인 안에 Skills + Commands + Subagents + Hooks + MCP 서버가 묶여 있음 |
| 앱 업데이트 | 플러그인 버전 업데이트 |
| 앱 삭제 | 플러그인 제거 |

누군가가 만든 워크플로우를 **한 번에 설치**해서 바로 사용할 수 있다. 하나하나 파일을 복사하고 설정할 필요가 없다.

## Block 0 · Plugin의 구조

Plugin은 Marketplace(GitHub 저장소)에 등록된다:

```
marketplace-repo/                # GitHub 저장소 (마켓플레이스)
├── .claude-plugin/
│   └── marketplace.json        # 마켓플레이스 카탈로그 (어떤 플러그인이 있는지)
└── my-plugin/                   # 플러그인 1개
    ├── .claude-plugin/
    │   └── plugin.json         # 플러그인 매니페스트 (이 폴더 안에만)
    ├── skills/                 # Skills 모음
    │   ├── skill-a/
    │   │   └── SKILL.md
    │   └── skill-b/
    │       ├── SKILL.md
    │       └── references/
    ├── commands/               # Commands 모음
    │   └── my-command.md
    └── agents/                 # Subagents 모음
        └── my-agent.md
```

> **핵심:** 매니페스트(`plugin.json`)와 마켓플레이스 카탈로그(`marketplace.json`)만 `.claude-plugin/` 폴더 안에 두고, `skills/`·`commands/`·`agents/`는 플러그인 루트에 둔다.

## Block 1 · 기획 조직에서의 Plugin 활용 시나리오

Plugin은 팀 단위로 워크플로우를 표준화할 때 진가를 발휘한다. 기획 조직에서 활용할 수 있는 3가지 시나리오를 살펴보자.

### 시나리오 1: UX 리서치 팀 표준

```
ux-research-plugin/
├── skills/
│   └── research-brief/          # 리서치 브리프 작성 Skill
│       └── SKILL.md             # 리서치 목적, 대상, 방법론 구조화
├── commands/
│   └── interview-guide.md       # /interview-guide — 인터뷰 가이드 생성
└── agents/
    └── insight-analyzer.md      # 인터뷰 데이터 → 인사이트 추출 Subagent (단일 .md 파일)
```

**효과:** 팀원 누구나 같은 형식의 리서치 브리프를 작성하고, 인터뷰 가이드를 생성하고, 분석 결과를 일관된 포맷으로 받을 수 있다.

### 시나리오 2: 서비스 기획 팀 표준

```
service-planning-plugin/
├── skills/
│   └── prd-template/            # PRD 작성 Skill
│       ├── SKILL.md             # 팀 PRD 구조에 맞춘 자동 생성
│       └── references/
│           └── prd-format.md    # 팀 PRD 표준 포맷
├── commands/
│   └── competitor-scan.md       # /competitor-scan — 경쟁사 빠른 분석
└── agents/
    └── spec-reviewer.md         # 스펙 문서 품질 리뷰 Subagent (단일 .md 파일)
```

**효과:** PRD의 구조가 팀 전체에서 통일되고, 경쟁사 분석 프로세스가 표준화되며, 스펙 리뷰를 자동으로 받을 수 있다.

### 시나리오 3: PMO 거버넌스

```
pmo-governance-plugin/
├── skills/
│   └── launch-checklist/        # 출시 체크리스트 Skill
│       └── SKILL.md             # 출시 전 필수 확인 항목 자동 점검
├── commands/
│   └── kpi-dashboard.md         # /kpi-dashboard — KPI 현황 요약
└── agents/
    └── quality-auditor.md       # 산출물 품질 감사 Subagent (단일 .md 파일)
```

**효과:** 출시 전 체크리스트 누락이 사라지고, KPI 현황을 빠르게 파악하며, 산출물 품질을 자동으로 감사받을 수 있다.

## Block 1 · 실전 사례 참고: 다른 사람들은 이런 Skill을 만들었다

Session 1~4를 마쳤으니, 실전에서 쓰이는 Skill 사례를 먼저 보자:

**사례 1: 미팅 정리 Skill** — 녹취록을 붙여넣으면 짧은 시간에 회의록 완성 (사례 기준)
- 요청: "녹취록을 주면 참석자, 핵심 안건 3~5개, 결정사항, 액션아이템(담당자+기한 테이블), 미결 사항으로 정리해줘"
- 효과: 팀원 전원이 같은 포맷의 회의록 사용. 지난 회의 결정사항 검색 용이

**사례 2: 블로그 아티클 Skill** — 데이터만 넣으면 발행 가능한 글이 나온다
- 요청: "사례 데이터(계정명, 조회수, 콘텐츠 링크)를 주면 인사이트 아티클을 작성해줘. 사례는 절대 지어내지 말 것. 톤앤매너 가이드는 references/에 별도 저장"
- 효과: 작성 시간이 크게 단축됨 (사례 기준). references/에 톤앤매너 가이드를 넣어서 다른 팀원이 써도 같은 퀄리티

> **공통점:** 반복 작업 + 우리만의 규칙 + 일관성 필요. Session 2에서 배운 "판단 체크리스트 4가지" 중 3개 이상 해당하는 작업들이다.

## Block 1 · (선택) 캡스톤 과제 — 나의 3-Skill 워크플로우 설계

**Step 5: 캡스톤 과제 — 나의 3-Skill 워크플로우 설계**

Session 1~4에서 배운 모든 것을 종합하여, 자신의 실제 업무에 적용할 워크플로우를 설계해보세요:

```text
내 업무에서 가장 자주 하는 작업 3가지를 골라서,
각각에 맞는 확장 기능(Skill, Command, Subagent 중)을 설계해줘.

각 항목에 대해 다음을 포함해줘:
1. 어떤 작업인지
2. 왜 이 확장 유형(Skill/Command/Subagent)을 선택했는지
3. SKILL.md 또는 Command 파일의 핵심 내용 (name, description, 역할)
4. 이 3개를 조합했을 때 전체 워크플로우가 어떻게 돌아가는지
```

- 결과를 검토하면서 "이건 Skill이 아니라 CLAUDE.md 규칙이 맞겠다" 같은 판단을 연습
- 설계가 마음에 들면 실제로 파일을 생성하여 테스트
