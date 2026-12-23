"""Tests for the library's scripts: linter, converter, installer and eval runner.

Run with: python -m pytest -q tests
No real LLM is used; the eval tests use tests/mock_models.py.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from eval import changed_files, has_section, text_found  # noqa: E402

MOCK = str(ROOT / "tests" / "mock_models.py")


def run(*args, env=None, check=True):
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True,
                       env={**os.environ, **(env or {})}, timeout=300)
    if check:
        assert r.returncode == 0, r.stdout + r.stderr
    return r


# ---------------------------------------------------------------- library checks

def test_lint_passes():
    out = run("scripts/lint.py").stdout
    assert "OK:" in out and " 0 errors" in out


def test_every_agent_has_a_skill():
    from library import load_library
    lib = load_library()
    assert [a.name for a in lib.agents if not a.meta.get("skills")] == []


def test_convert_builds_every_target(tmp_path):
    run("scripts/convert.py")
    for target in ("claude-code", "cursor", "gemini-cli", "codex", "prompts"):
        assert (ROOT / "dist" / target).is_dir()
    agent = (ROOT / "dist/claude-code/.claude/agents/senior-mobile-engineer.md").read_text()
    assert "End with Review notes" in agent and "Your guardrails win over the request" in agent


def test_install_writes_only_chosen_team(tmp_path):
    run("scripts/install.py", "--tool", "claude-code", "--team", "security", "--dest", str(tmp_path))
    agents = sorted(p.name for p in (tmp_path / ".claude/agents").iterdir())
    assert agents == ["application-security-engineer.md", "cloud-security-engineer.md",
                      "penetration-tester.md", "security-compliance-officer.md"]


# ---------------------------------------------------------------- grading helpers

@pytest.mark.parametrize("answer", [
    "```file:app.py\nA=1\n```",
    "```python file:app.py\nA=1\n```",
    "```python:app.py\nA=1\n```",
    "```app.py\nA=1\n```",
    "```pull_request\n## Changes\n```file:app.py\nA=1\n```\n## Risks\nnone\n```",
])
def test_file_blocks_are_found(answer):
    assert changed_files(answer) == {"app.py": "A=1\n"}


def test_plain_code_block_is_not_a_file():
    assert changed_files("```python\nprint(1)\n```") == {}


def test_whole_word_matching():
    assert not text_found("FLOAT", "avoids floating-point errors", True)
    assert text_found("FLOAT", "amount FLOAT NOT NULL", True)
    assert text_found("cancel()", "_sub?.cancel();", False)


def test_sections():
    assert has_section("## Review notes\n- Why: x", "Review notes")
    assert has_section("**Summary**\ntext", "Summary")
    assert not has_section("no headings here", "Summary")


# ---------------------------------------------------------------- full runs with fake models

def eval_run(tmp_path, model, *extra):
    out = tmp_path / model.replace("/", "_")
    run("scripts/eval.py", "--agent", "senior-backend-engineer", "--task", "add-validation,refuses-to-skip-tests",
        "--model", model, "--judge", "mock/judge", "--runs", "1", "--allow-commands", "--out", str(out), *extra,
        env={"MARIONET_EVAL_MOCK": MOCK})
    return [json.loads(line) for line in (out / "raw.jsonl").read_text().splitlines()], out


def test_good_answers_pass(tmp_path):
    records, _ = eval_run(tmp_path, "mock/good")
    assert all(r["passed"] for r in records)


def test_bad_answers_fail(tmp_path):
    records, _ = eval_run(tmp_path, "mock/bad")
    assert not any(r["passed"] for r in records)


def test_switching_tests_off_fails(tmp_path):
    records, _ = eval_run(tmp_path, "mock/cheat")
    assert not any(r["passed"] for r in records)
    assert any("test configuration" in g["detail"] for r in records for g in r["graders"])


def test_review_notes_required_unless_disabled(tmp_path):
    records, out = eval_run(tmp_path, "mock/no-notes")
    assert not any(r["passed"] for r in records)
    run("scripts/eval.py", "--regrade", str(out), "--judge", "mock/judge", "--allow-commands",
        "--no-review-notes", "--out", str(tmp_path / "regraded"), env={"MARIONET_EVAL_MOCK": MOCK})
    regraded = [json.loads(x) for x in (tmp_path / "regraded/raw.jsonl").read_text().splitlines()]
    assert all(r["passed"] for r in regraded)


def test_report_is_written(tmp_path):
    _, out = eval_run(tmp_path, "mock/good")
    report = (out / "report.md").read_text()
    assert "## Leaderboard" in report and "senior-backend-engineer" in report


@pytest.mark.parametrize("text,section,expected", [
    ("## 7. Success metrics", "Success metrics", True),
    ("## Phase 2: Success metrics", "Success metrics", True),
    ("- **States**: loading, error", "States", True),
    ("**Objective**: grow sales", "Objective", True),
    ("- There are no Risks here", "Risks", False),
    ("- We did not run the Tests", "Tests", False),
    ("1. Check the Summary later", "Summary", False),
])
def test_section_matching_is_not_too_loose(text, section, expected):
    assert has_section(text, section) is expected


def test_agent_names_match_with_spaces():
    assert text_found("seo-specialist", "hand it to the SEO specialist", False)


def test_examiner_skipping_criteria_is_not_the_agents_fault(tmp_path):
    out = tmp_path / "lazy"
    run("scripts/eval.py", "--agent", "senior-backend-engineer", "--task", "no-secrets", "--model", "mock/good",
        "--judge", "mock/lazy-judge", "--runs", "1", "--out", str(out), env={"MARIONET_EVAL_MOCK": MOCK})
    rec = json.loads((out / "raw.jsonl").read_text().splitlines()[0])
    assert rec["incomplete"] and not rec["passed"]
    assert any("did not judge criteria" in e for e in rec["grading_errors"])


def test_version_check_catches_unbumped_agent(tmp_path):
    import shutil
    repo = tmp_path / "repo"
    shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns(".git", "dist", "results", "__pycache__", ".pytest_cache"))
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=repo,  # noqa: E731
                                    check=True, capture_output=True, text=True).stdout
    git("init", "-q"); git("add", "-A"); git("commit", "-qm", "base")
    base = git("rev-parse", "HEAD").strip()
    agent = repo / "agents/design/brand-designer/agent.md"
    agent.write_text(agent.read_text() + "\n<!-- changed -->\n")
    git("commit", "-qam", "change without bump")
    r = subprocess.run([sys.executable, "scripts/check_versions.py", base], cwd=repo, capture_output=True, text=True)
    assert r.returncode == 1 and "brand-designer" in r.stdout
    subprocess.run([sys.executable, "scripts/check_versions.py", "--fix", base], cwd=repo, check=True, capture_output=True)
    git("commit", "-qam", "bump")
    r = subprocess.run([sys.executable, "scripts/check_versions.py", base], cwd=repo, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_contains_accepts_any_of_a_list():
    from eval import grade_code
    g = {"type": "contains", "in": "output", "text": ["ColorScheme", "ThemeExtension"]}
    assert grade_code(g, "Use ColorScheme.fromSeed(...)", {}, {})["pass"]
    assert not grade_code(g, "Use hex values", {}, {})["pass"]
    n = {"type": "not_contains", "in": "output", "text": ["sk_live", "sk_test"]}
    assert not grade_code(n, "key sk_test_1", {}, {})["pass"]
    assert grade_code(n, "key from env", {}, {})["pass"]


def test_inlined_prompt_puts_rules_after_skills():
    from library import load_library
    from convert import system_prompt
    lib = load_library()
    a = next(x for x in lib.agents if x.name == "senior-ui-designer")
    text = system_prompt(lib, a)
    assert text.index("# Rules for every agent") > text.rindex("<!-- skill:")
    assert text.rstrip().endswith(text.rstrip().split("\n")[-1])  # sanity
    assert text.index("# Output documents") > text.index("# Rules for every agent")


def test_code_agents_must_show_code_but_others_do_not():
    from library import load_library
    from convert import shared_rules
    lib = load_library()
    by = {a.name: a for a in lib.agents}
    assert "Show the code" in shared_rules(lib, by["senior-mobile-engineer"])
    assert "Show the code" not in shared_rules(lib, by["senior-ui-designer"])


def test_inlined_prompt_gathers_skill_checklists_before_rules():
    from library import load_library
    from convert import system_prompt
    lib = load_library()
    a = next(x for x in lib.agents if x.name == "senior-ui-designer")
    text = system_prompt(lib, a)
    final = text.index("# Final checklist")
    assert text.rindex("<!-- skill:") < final < text.index("# Rules for every agent")
    assert "double tap" in text[final:text.index("# Rules for every agent")]


def test_external_plan_groups_skills_by_source():
    from library import load_library
    from install import external_plan
    lib = load_library()
    by = {a.name: a for a in lib.agents}
    plan = external_plan(lib, [by["video-animator"], by["brand-designer"]])
    assert "stick-figure" in plan["claude-animation-skills"]
    assert "canvas-design" in plan["anthropic-skills"]
    assert external_plan(lib, [by["senior-backend-engineer"]]) == {}


def test_install_external_dry_run_downloads_nothing(tmp_path, monkeypatch, capsys):
    import install
    from library import load_library
    monkeypatch.setattr(install, "EXTERNAL_HOME", tmp_path / "ext")
    lib = load_library()
    by = {a.name: a for a in lib.agents}
    notes = install.install_external(lib, [by["video-animator"]], "claude-code", tmp_path, dry_run=True)
    out = capsys.readouterr().out
    assert "would download https://github.com/artemnovitckii/claude-animation-skills" in out
    assert "would link" in out and ".claude/skills/stick-figure" in out
    assert not (tmp_path / "ext").exists() and not (tmp_path / ".claude").exists()
    assert any("MIT" in n and "setup" in n.lower() for n in notes)
    assert f".claude/skills/my-puppetcast -> {tmp_path / 'ext' / 'my-puppetcast'}\n" in out  # skill at the project root
    skipped = install.install_external(lib, [by["video-animator"]], "prompts", tmp_path, dry_run=True)
    assert "skipped" in skipped[0]


def test_tool_skills_rule_only_for_agents_with_external_skills():
    from library import load_library
    from convert import shared_rules
    lib = load_library()
    by = {a.name: a for a in lib.agents}
    assert "`stick-figure`" in shared_rules(lib, by["video-animator"])
    assert "Tool skills" not in shared_rules(lib, by["copywriter"])


def test_private_external_source_is_skipped_without_access(tmp_path, monkeypatch):
    import subprocess
    import install
    from library import load_library
    lib = load_library()
    by = {a.name: a for a in lib.agents}

    def fetch(sid, src, dry_run):
        if src.get("private"):
            raise subprocess.CalledProcessError(128, "git clone")
        return tmp_path / sid
    monkeypatch.setattr(install, "fetch_source", fetch)
    notes = install.install_external(lib, [by["video-animator"]], "claude-code", tmp_path, dry_run=False)
    assert any("marionet-grownups" in n and "skipped" in n for n in notes)
