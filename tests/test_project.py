from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_claude_md_states_the_build_rules() -> None:
    claude_md = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    assert "decisions/product.toml" in claude_md
    assert "node_converge.py" in claude_md


def test_requirements_are_pinned() -> None:
    reqs = [
        line.strip()
        for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    assert reqs, "requirements.txt must not be empty"
    for req in reqs:
        assert "==" in req, f"Unpinned requirement: {req}"


def test_raw_data_and_models_stay_out_of_git() -> None:
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    assert "data/" in gitignore or "*.pt" in gitignore


def test_readme_records_d0_decision() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "baseline_first" in readme
