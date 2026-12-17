#!/usr/bin/env python3
"""Lv.2 블록 파일 구조 검사. 실패 시 exit 1. (Lv.3·Lv.4의 check_blocks.py와 같은 규칙)"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".claude/skills"
# README 커리큘럼 표와 같아야 한다 (S1 46 + S2 35 + S3 30 + S4 35 + WS 25 = 171분)
SKILLS = {
    "session1-claude-md": {"block0-concept.md": 12, "block1-hands-on.md": 14,
                           "block2-advanced.md": 10, "block3-project-structure.md": 10},
    "session2-skills": {"block0-concept.md": 10, "block1-structure.md": 12, "block2-hands-on.md": 13},
    "session3-mcp-hooks": {"block0-mcp.md": 10, "block1-hooks.md": 10, "block2-hands-on.md": 10},
    "session4-agents": {"block0-subagent-concept.md": 12, "block1-subagent-design.md": 13,
                        "block2-agent-teams.md": 10},
    "workshop-plugins": {"block0-concept.md": 10, "block1-hands-on.md": 15},
}
STOP_LINE = '실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.'
FILES = ["README.md", "progress.md"]
# 절마다 그 절 안에 있어야 하는 표지
REQUIRED = {"EXPLAIN": ["🎙️"],
            "EXECUTE": ["✅ **이렇게 되면 성공:**", "**막힐 때:**", STOP_LINE],
            "QUIZ": ["**문제:**", "**적용 문제"]}
SESSION_IDS = dict(zip(SKILLS, ("S1", "S2", "S3", "S4", "WS")))


def sections(text: str) -> list:
    """펜스·HTML 주석을 뺀 본문을 '## ' 제목으로 나눈 (제목, 본문) 목록."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^(```+).*?^\1\s*$", "", text, flags=re.S | re.M)
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return [(h.strip(), body) for h, body in zip(parts[1::2], parts[2::2])]


def check_quiz(quiz: str) -> list:
    """문항 2개, 문항마다 정답 1개, 정답이 그 문항의 선택지에 있는지."""
    items = re.split(r"^(?=\*\*(?:문제:|적용 문제))", quiz, flags=re.M)[1:]
    errors = [] if len(items) == 2 else [f"퀴즈 {len(items)}문항 (2문항이어야 함)"]
    for i, item in enumerate(items, 1):
        answers = re.findall(r"^\*\*정답:\*\* ([A-Z])", item, re.M)
        options = re.findall(r"^\| ([A-Z]) \|", item, re.M)
        if len(answers) != 1 or answers[0] not in options:
            errors.append(f"퀴즈 {i}번: 정답 {answers}, 선택지 {options}")
    return errors


def check_skill(skill: str, blocks: dict) -> list:
    errors = []
    base = SKILLS_DIR / skill
    for name in blocks:
        path = base / "references" / name
        tag = f"{skill}/{name}"
        if not path.exists():
            errors.append(f"{tag}: 파일 없음")
            continue
        text = path.read_text(encoding="utf-8")
        pairs = sections(text)
        if [h for h, _ in pairs if h in REQUIRED] != list(REQUIRED):
            errors.append(f"{tag}: 절이 EXPLAIN → EXECUTE → QUIZ 순서로 한 번씩이 아님")
        secs = dict(pairs)
        for sec, marks in REQUIRED.items():
            errors += [f"{tag}: {sec}에 '{m}' 없음" for m in marks if m not in secs.get(sec, "")]
        errors += [f"{tag}: {e}" for e in check_quiz(secs.get("QUIZ", ""))]
        if len(text.splitlines()) > 140:
            errors.append(f"{tag}: {len(text.splitlines())}줄 (140 이하)")
        if "references/more.md" in text and not (base / "references/more.md").exists():
            errors.append(f"{tag}: more.md를 가리키지만 없음")
    router = base / "SKILL.md"
    if not router.exists():
        return errors + [f"{skill}/SKILL.md: 파일 없음"]
    rt = router.read_text(encoding="utf-8")
    for name, minutes in blocks.items():
        if f"@references/{name}" not in rt:
            errors.append(f"{skill}/SKILL.md: {name} 라우팅 없음")
        num = re.search(r"block(\d)", name).group(1)
        row = re.search(rf"^\|\s*{num}\s*\|.*~\d+분.*$", rt, re.M)
        if not row or f"~{minutes}분" not in row.group(0):
            errors.append(f"{skill}/SKILL.md: 시작 표 Block {num} 행에 ~{minutes}분 없음")
    extra = {p.name for p in (base / "references").glob("block*.md")} - set(blocks)
    errors += [f"{skill}: {n}이 목록에 없음" for n in sorted(extra)]
    # 템플릿 경로: SKILL.md는 스킬 폴더 기준, 학습자가 보는 문서는 레포 루트 기준
    for md in base.rglob("*.md"):
        root = base if md == router else ROOT
        for ref in re.findall(r"[\w./-]*templates/[\w.-]+\.md", md.read_text(encoding="utf-8")):
            if not (root / ref).is_file():
                errors.append(f"{skill}/{md.name}: {ref} 없음")
    for marker in ("STOP PROTOCOL", "산출물 확인"):
        if marker not in rt:
            errors.append(f"{skill}/SKILL.md: {marker} 없음")
    return errors


def main() -> int:
    errors = []
    for skill, blocks in SKILLS.items():
        errors += check_skill(skill, blocks)
    ids = [f"{SESSION_IDS[s]} Block {i}:" for s, b in SKILLS.items() for i in range(len(b))]
    for f in FILES:
        text = (ROOT / f).read_text(encoding="utf-8") if (ROOT / f).exists() else ""
        errors += [f"{f}: '{i}' 줄 없음" for i in ids if i not in text]
        if f == "README.md":
            errors += [f"{f}: ~{sum(b.values())}분({s}) 없음" for s, b in SKILLS.items()
                       if not re.search(rf"{s}/.*~{sum(b.values())}분", text)]
            mins = [sum(b.values()) for b in SKILLS.values()]
            core, opt = sum(mins[:2]), sum(mins[2:])      # 필수 S1·S2, 선택 S3·S4·WS
            errors += [f"{f}: '{m}' 없음" for m in (
                f"필수 약 {core}분(S1·S2) + 선택 약 {opt}분", f"| **필수** (~{core}분)",
                f"| **선택** (~{opt}분)") if m not in text]
    total = sum(sum(b.values()) for b in SKILLS.values())
    if total != 171:
        errors.append(f"블록 합계 {total}분 (171이어야 함)")
    count = sum(len(b) for b in SKILLS.values())
    print("\n".join(errors) if errors else f"OK: {count}블록 구조 통과")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
