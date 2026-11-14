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
REQUIRED = ["## EXPLAIN", "🎙️", "## EXECUTE", "✅ **이렇게 되면 성공:**",
            "**막힐 때:**", "## QUIZ", "**정답:**", "**적용 문제"]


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
        errors += [f"{tag}: '{m}' 없음" for m in REQUIRED if m not in text]
        if text.count("**정답:**") < 2:
            errors.append(f"{tag}: 퀴즈 2문항 필요")
        if len(text.splitlines()) > 140:
            errors.append(f"{tag}: {len(text.splitlines())}줄 (140 이하)")
        pos = [text.find(h) for h in ("## EXPLAIN", "## EXECUTE", "## QUIZ")]
        if -1 not in pos and pos != sorted(pos):
            errors.append(f"{tag}: 절 순서가 EXPLAIN → EXECUTE → QUIZ가 아님")
        if STOP_LINE not in text:
            errors.append(f"{tag}: Phase A 종료 문구 없음")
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
    # 템플릿 참조가 실제 파일을 가리키는지 (다른 세션의 템플릿을 가리킬 수 있다)
    refs = set(re.findall(r"templates/([\w./-]+\.md)", "".join(
        p.read_text(encoding="utf-8") for p in base.rglob("*.md"))))
    for ref in refs:
        if not list(SKILLS_DIR.glob(f"*/templates/{ref}")):
            errors.append(f"{skill}: templates/{ref} 참조되지만 없음")
    for marker in ("STOP PROTOCOL", "산출물 확인"):
        if marker not in rt:
            errors.append(f"{skill}/SKILL.md: {marker} 없음")
    return errors


def main() -> int:
    errors = []
    for skill, blocks in SKILLS.items():
        errors += check_skill(skill, blocks)
    errors += [f"{f}: 파일 없음" for f in FILES if not (ROOT / f).exists()]
    total = sum(sum(b.values()) for b in SKILLS.values())
    if total != 171:
        errors.append(f"블록 합계 {total}분 (171이어야 함)")
    count = sum(len(b) for b in SKILLS.values())
    print("\n".join(errors) if errors else f"OK: {count}블록 구조 통과")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
