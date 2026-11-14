# Changelog

이 워크샵의 주요 변경 이력. 형식은 [Keep a Changelog](https://keepachangelog.com/) 기반. 시리즈 공통 표준은 제작자 내부 문서 `workshop-series-standard`를 따른다.

## [2026-11-14] — 형식 통일 (Lv.3·Lv.4와 같은 블록 구조)

- 블록 15개: `🎙️ 설명 대본`, `막힐 때`, Phase A 종료 문구 추가. 퀴즈 표지를 `문제` / `적용 문제 (시나리오)`로 통일. 모든 블록 140줄 이하
- 줄이면서 뺀 내용은 지우지 않고 세션별 `references/more.md`(더 보기)로 옮겼다. 튜터는 학습자가 물을 때만 펼친다. 워크숍 Block 1의 캡스톤 과제도 선택 과제로 여기에 있다
- 스킬 5개: Phase B에 산출물 확인 0단계 추가 — 블록에서 만들기로 한 것이 없으면 퀴즈를 미루고 해당 Step으로 돌려보낸다. 블록별 확인 대상 표, "마친 뒤" 안내 추가
- README: 필수 구간(S1·S2)과 선택 구간(S3·S4·WS) 표시, 다음 편(Lv.3) 안내
- `scripts/check_blocks.py` 추가 (블록 구조 검사)
- 플러그인 목록 명령 정정: 터미널은 `/plugin` → Installed 탭, VS Code는 `/plugins` (WS Block 0·1)
- SKILL.md의 참조 파일 연결을 `@references/…`에서 마크다운 링크로 정정 (S2 Block 1·2, skill-template)
- 공식 문서 재확인 6건 반영: `<important if>` 예시를 `.claude/rules/` + `paths:` 조건부 규칙으로 교체(S1 Block 2), skill-creator는 Customize > Skills에서 켜는 Anthropic 제공 스킬(S2 Block 2), `/simplify`는 변경된 코드 전용(S2 Block 0), 커넥터 메뉴는 Customize → Connectors이고 자동 연동은 claude.ai 구독 로그인일 때만(S3 Block 2), 지원 IDE 표기와 새 세션 여는 법(README, S1 Block 1)

## [2026-11-14] — 공식 문서 대조 반영

### Fixed (수정)

- 권한 모드 이름: Ask permissions → Manual, Auto accept edits → Edit automatically(데스크톱 앱: Accept edits), Auto 모드 추가. "4단계" → "5가지" (S1 Block 0·1, README)
- `/recap`은 현재 세션 한 줄 요약(이전 대화 이어가기는 `/resume`), `/cost` → `/usage`(별칭 `/cost`) (S1 Block 0·2)
- MCP 서버 위치: settings.json이 아니라 `.mcp.json`(팀 공유)·`~/.claude.json`(개인). settings.json = 권한 + Hook + 플러그인 설정 (S1 Block 2·3, S3 Block 0)
- CLAUDE.md 여러 개는 덮어쓰지 않고 모두 합쳐 로드됨(관리 정책 → 사용자 → 프로젝트 → local 순). "강제력 순위" 표를 로드 순서 표로 정정 (S1 Block 3)
- commands/는 레거시(계속 동작). 새로 만들 땐 skills/ + `disable-model-invocation: true` (S1 Block 3, S2 Block 0)
- `/batch`는 git 저장소 코드 대량 변경용. 문서·CSV 병렬 처리는 서브에이전트 병렬 실행으로 교체 (S2 Block 0, S4 Block 2 본문·퀴즈 2, README·progress.md 체크리스트)
- `allowed-tools`는 도구 제한이 아니라 사전 승인 (S2 Block 1)
- Hook: 핸들러 유형(셸 명령 외 HTTP·프롬프트형 등), 이벤트 수(30개 가까이), 명령 Hook 출력은 화면에 안 보임 → 실습을 `./change-log.txt` 기록으로 교체 (S3 Block 1·2, hook-template)
- `/agents`는 최신 버전에서 관리 화면을 열지 않음 → 에이전트 생성은 Claude에게 요청, 확인은 `@` 자동완성 목록 (S4 Block 0·1 본문·성공 기준)
- 에이전트 호출 형식: `@` 입력 후 목록에서 선택, 직접 입력은 `@agent-이름` (S4 Block 0·1 본문·퀴즈 2, subagent-template)
- Explore 내장 에이전트 모델: Haiku → 메인 대화 모델을 따름 (S4 Block 0)
- Agent Teams 켜는 법(`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` + 자연어로 팀원 띄우기, 리드는 메인 세션). 기존 예시는 서브에이전트 위임임을 명시 (S4 Block 2)
- Plugin 구성에 Hooks·MCP 서버 추가, 설치 형식 `/plugin install {이름}@{마켓플레이스}`, 갱신은 `git pull`이 아니라 마켓플레이스 업데이트 (WS Block 0·1 본문·퀴즈)
- 플랜 이름: Teams → Team, Ultra 추가 (README)

### Changed (변경)

- README 시리즈 위치 표기를 로드맵 기준(Lv.1~Lv.4 + 선택 분기)으로 추가

## [2026-06-14] — 9+ 품질 개선

### Added (추가)

- 모든 EXECUTE에 `✅ 이렇게 되면 성공` 성공 기준(P1)
- 각 블록 QUIZ에 적용형(시나리오) 문항 + 오답 이유 해설(P3)
- 진도 영속화·적응형 건너뛰기·오답 remediation 규칙과 루트 `progress.md`(P4)
- 버전 의존 정보용 변동 정보 박스(P2, 세션별 핵심 1~2곳)
- 작동하는 end-to-end 예제: 서브에이전트 생성→`@`호출→결과 확인, 스킬→플러그인 패키징→로컬 설치
- 안전 경고: MCP 프롬프트 인젝션·토큰 최소권한, Hook exit code 2 부작용, Plan Mode 보고 우선
- README 제작자 푸터, `LICENSE`(All rights reserved, 개인 학습 이용 허용), `.markdownlint.jsonc`

### Changed (변경)

- NAVER 조직 콘텐츠를 vendor-neutral로 일반화(내부 위키 URL·내부 이메일·사내 전용 도구명 제거)
- 무출처 정량 주장 완충, 용어("컨텍스트 오염")·난이도 표기 통일

### Fixed (수정)

- Hook 이벤트 `PostResponse`(없는 이벤트) → `Stop`
- Subagent 정의를 `.claude/agents/<name>.md` 단일 파일로 정정(폴더+SKILL.md 오표기 제거)
- Plugin 매니페스트를 `.claude-plugin/plugin.json`으로 정정
- MCP JSON `"type":"url"` → `"type":"http"`, 위치를 `.mcp.json`/`~/.claude.json`로 정정
- 깨진 `@templates/skill-template.md` 참조를 실존 경로로 복구
