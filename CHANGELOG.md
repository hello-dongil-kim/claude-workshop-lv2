# Changelog

이 워크샵의 주요 변경 이력. 형식은 [Keep a Changelog](https://keepachangelog.com/) 기반. 시리즈 공통 표준은 제작자 내부 문서 `workshop-series-standard`를 따른다.

## [2026-12-18] — 최종 점검 반영

- 튜터: 건너뛴 블록도 산출물이 이미 있으면 퀴즈 뒤 `[x]`로 기록 (다섯 세션 공통)
- S1 Block 1: 튜터 대화에서 `/clear`를 쓰면 진행이 끊기므로 새 탭에서 확인. S3 Block 2: Hook 시험 파일은 매번 새 이름
- Plugins Block 1: 데스크톱 앱만 있을 때의 완료 조건. 스킬 템플릿의 참조 절 안내
- README를 다시 씀: 시작하기를 맨 앞에 두고, 왜 이 편인지·진행 방식·진도 저장을 쉬운 말로 정리. 낡은 빠른 시작 체크리스트는 뺌
- Plugins 튜터: 설치 명령이 없는 환경은 `marketplace.json`과 복사된 스킬 파일까지 확인
- README: 선택 세션의 산출물을 실제 실습 범위에 맞춤(Hook은 확인 뒤 지움, 플러그인은 내 컴퓨터 설치까지)

## [2026-12-17] — 전체 재검토 (공식 문서 재대조 + Codex 검토)

### Fixed (수정)

- 권한 모드: 이름을 Accept edits로 통일. 터미널·VS Code 대화는 v2.1.283부터 Auto로 시작한다고 명시. 바로 아래 11-14 항목의 "Edit automatically"는 이후 바뀐 이름이다 (S1 Block 0·1, README)
- 스킬 description: "키워드를 맞춰 켠다"를 "하는 일 + 쓸 상황을 보고 Claude가 판단한다"로 정정. commands/는 Claude도 부를 수 있어 "수동 전용" 설명과 퀴즈를 교체 (S1 Block 3, S2 전체, 템플릿)
- `rules/`는 `paths`가 없으면 매 세션, 있으면 그 경로를 다룰 때 읽힌다 (S1 Block 3)
- Notion 연결에 로그인(`/mcp` 인증) 단계 추가. 프로젝트 공유 설정도 승인·로그인은 팀원마다 한다 (S3 Block 0·2)
- 백업 Hook 예시가 같은 초에 쓴 두 파일을 서로 덮어쓰던 문제 수정 (hook-template)
- Hook 하나로 민감정보 유출을 막는다고 읽히던 퀴즈를 지정한 폴더의 읽기 차단으로 좁힘 (S3 Block 1)
- 플러그인으로 묶을 때 SKILL.md를 옮기던 것을 스킬 폴더 전체 **복사**로 정정. 설치 전 출처 확인, 구조 검사(`claude plugin validate`), VS Code·데스크톱 설치 경로 추가 (WS Block 0·1)
- 프롬프트에 적힌 템플릿 경로를 레포 루트 기준 실제 경로로 정정 (S1·S2·S4·WS)
- `Task` 도구 → `Agent` 도구, `model`에 `inherit`·`fable` 추가, 새 에이전트 파일은 몇 초 안에 인식됨, 30개 입력은 묶음으로 병렬 처리 (S4)
- 웹 앱(클라우드 세션)은 이 실습 환경에서 제외. 공식 문서 주소를 code.claude.com/docs로 교체
- 깨진 글자 2곳 복구 (S1 Block 0, plugin-template)

### Changed (변경)

- 튜터: 건너뛰기는 요약 뒤 멈추고 다음 턴에 퀴즈. 산출물이 없으면 `[x]` 대신 `퀴즈만`. 이어가기는 번호가 가장 낮은 미완료 블록부터, `퀴즈만` 블록만 남으면 그 실습부터. 질문 도구가 없으면 채팅으로 출제. 실습 중 입력을 다른 세션의 시작으로 받아들이지 않음
- 블록별 확인 대상을 성공 기준과 맞춤. S1 Block 1에 작은 파일을 만들어 확인하는 정리 단계 추가
- Hook 실습은 개인용 `settings.local.json`에 걸고, 시험 전후 줄 수를 비교하고, 끝나면 제거. Windows용 명령 추가
- 워크숍 Block 1은 S2에서 만든 Skill을 재료로 쓴다(같은 제작을 두 번 하지 않음)
- 조사용 에이전트 예시의 도구를 `WebSearch`로 축소
- 소요 시간을 필수 약 81분 + 선택 약 90분으로 표기

### Added (추가)

- `.gitignore` (개인 설정, 실습 산출물)
- `scripts/check_blocks.py`: 절 안에서 표지·정답·선택지를 확인, 템플릿 경로 실재 확인, 절이 순서대로 한 번씩인지 확인, README·progress.md의 블록 목록과 시간(필수·선택 합계 포함) 대조
- LICENSE: 실습용 복사·수정과 팀 안에서의 전달을 허용한다고 명시
- 건너뛴 블록의 퀴즈와 산출물 확인이 충돌하던 규칙 정리, 질문 도구가 없을 때 시작 블록도 채팅으로 선택, 설치가 막힌 환경의 플러그인 확인 대상 정정
- README의 Lv.1 비교표를 Lv.1 재구성(2026-12-18)에 맞춤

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
